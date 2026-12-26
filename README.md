# NOVA Market Ledger

**[Quant-Grade](https://github.com/Quant-Grade) / RaveBear**   ·   Market hypotheses and outcome accountability

A forecast says the target follows a crossing, a retest and three held closes. You can find all of them on the chart and still have a failed forecast. The order matters.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/G-NOVA-Market-Ledger-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/G-NOVA-Market-Ledger-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/forecast-ledger.md)

![Completed — Matched](art/first.svg)

## Try the public edition

Save [demo.html](demo.html) with **Download raw file** and open it locally. The browser compares 8 synthetic scenarios evaluated by the [Python model](demo.py). Use **Inspect the sample input** to see the values behind each decision.

Start with the completed sequence and move the target earlier. Compare a window that is still open with one that ran out of time. A missing observation stops the review if the result is still undecided.

![Early target — Target too early](art/compare.svg)

| Scenario | Expected result |
| --- | --- |
| Completed | Matched |
| Early target | Target too early |
| Open window | Pending |
| Timeout | Partial |
| Missing bar | Unscorable |
| Invalidated | Contradicted |
| No cross | No trigger |
| Broken hold | Sequence broken |

The list is chronological and starts after the recorded forecast. Each event occupies a separate observation. This exercise scores a single predefined attempt.

## Run it with your own inputs

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

For a custom run, copy the following input into `trial.json`, change one value and run `python demo.py --input trial.json`. Keep the same field names and types.

```json
{
  "events": [
    "cross",
    "retest",
    "hold",
    "hold",
    "hold",
    "target"
  ],
  "closed": true
}
```

[The tests](test_demo.py) check the expected outcomes in [cases.json](cases.json), repeat each evaluation and verify that the input stayed intact. The offline view contains the original examples and does not read your custom file.

---

**Inside the wider project** · The following design notes cover the source project. Any historical results refer to those earlier builds.

## Review the call as it was written

The ledger pairs an original conditional statement with a later observation. It retains the recording time, the latest eligible input, the trigger, the invalidation rule and the deadline. That makes a deceptively simple question answerable. Was the call already on record when the event occurred?

## An example where order changes the answer

Suppose the condition requires a fresh crossing, a held retest and three subsequent closes. The target must still be untouched when that sequence completes. If the target comes first, the later retest cannot retroactively earn credit. If the first attempt failed and the original rule allows one attempt, a cleaner second approach belongs to a different hypothesis.

The review distinguishes an observed match, a contradiction, a partial path and a condition that never triggered. A horizon still in progress stays pending. Missing inputs or a statement too vague to evaluate belong in an unscorable category. Combining all those cases into one percentage would hide which question the percentage answers.

| Component | What to check |
| --- | --- |
| **Original entry** | Pin the conditional statement, the available observations and the deadline. |
| **Later evidence** | Use confirmed observations and preserve time order. An overlapping candle can leave order unknown. |
| **Disposition** | Append the result to the original identifier and carry only genuinely open horizons forward. |

## Clock discipline

The records group checkpoints by Eastern calendar date and preserve observation times in UTC. A daily reset and a session anchor can give different reference prices. A later reader needs the original definition. An incomplete tape sample cannot establish cumulative flow over a wider window.
