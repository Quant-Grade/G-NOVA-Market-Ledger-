"""Quant-Grade / NOVA Market Ledger | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(events, closed):
    rule = ["cross", "retest", "hold", "hold", "hold", "target"]
    step = 0
    answer = None
    seen = 0
    for event in events:
        seen += 1
        if event in ("missing", "ambiguous"):
            answer = "Unscorable"
            break
        if event == "invalidate":
            answer = "Contradicted"
            break
        if event == "target" and step < 5:
            answer = "Target too early"
            break
        if event == rule[step]:
            step += 1
            if step == len(rule):
                answer = "Matched"
                break
        elif step > 0:
            answer = "Sequence broken"
            break
    if not answer:
        answer = "Pending" if not closed else ("Partial" if step else "No trigger")
    return answer, [
        ("Review horizon", "Closed" if closed else "Open", closed),
        ("Events inspected", str(seen), answer != "Unscorable"),
        ("Ordered steps", f"{step} / 6", step == 6),
        ("Held closes", str(min(3, max(0, step-2))), step >= 5),
    ]


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
