# NOVA Market Ledger

[Quant-Grade](https://github.com/Quant-Grade)  /  [Field guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md)  /  Research accountability

I built this research ledger to keep a conditional claim attached to its original wording, recording time and deadline. A reviewer can then reconstruct which part of the sequence happened first.

[**Download the offline demo**](https://raw.githubusercontent.com/Quant-Grade/G-NOVA-Market-Ledger-/main/demo.html) · [Project ZIP](https://github.com/Quant-Grade/G-NOVA-Market-Ledger-/archive/refs/heads/main.zip) · [Engineering notes](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/forecast-ledger.md)

## Did the forecast exist before the event?

The full replay stops on a premature target. A later retest cannot rescue it. A path that starts correctly and runs out of time gets a separate verdict.

![A confirmed sequence matches. A premature target ends the case. An unfinished sequence at the deadline is partial.](docs/decision.svg)

The [short guide](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/forecast-ledger.md) uses “partial” for any target before confirmation. Here **Target too early** ends the case immediately. **Partial** means an unfinished sequence at expiry. The public cases use invented events. The actual research ledger stays private.

## An example where order changes the answer

Suppose the condition requires a fresh crossing, a held retest and three subsequent closes. The target must still be untouched when that sequence completes. If the target comes first, the later retest cannot retroactively earn credit. If the first attempt failed and the original rule allows one attempt, a cleaner second approach belongs to a different hypothesis.

The review distinguishes an observed match, a contradiction, a partial path and a condition that never triggered. A horizon still in progress stays pending. Missing inputs or a statement too vague to evaluate belong in an unscorable category. Combining all those cases into one percentage would hide which question the percentage answers.

<details>
<summary>Inspect the responsibilities</summary>

- **Original entry** · Pin the conditional statement, the available observations and the deadline.
- **Later evidence** · Use confirmed observations and preserve time order. An overlapping candle can leave order unknown.
- **Disposition** · Append the result to the original identifier and carry only genuinely open horizons forward.

</details>

## Clock discipline

The records group checkpoints by Eastern calendar date and preserve observation times in UTC. A daily reset and a session anchor can give different reference prices. A later reader needs the original definition. An incomplete tape sample cannot establish cumulative flow over a wider window.

## Try the same events in another order

Save [demo.html](demo.html) with **Download raw file** and open it locally. Choose **Inspect the sample input** to compare the saved cases with the [Python exercise](demo.py).

![Completed — Matched](art/first.svg)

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

Move the target earlier without changing the event vocabulary. Compare a partial path at the deadline with one that still has time left.

### Run locally

Use Python 3.11 or later in the extracted project directory. The examples use the standard library.

```sh
python demo.py
python -m unittest -v
```

<details>
<summary>Change the input and check the result</summary>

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

</details>

---

Algorithm Lab studies how the comparison itself can change the conclusion.

**Continue to [Algorithm Lab](https://github.com/Quant-Grade/QG-Algorithm-Lab-)** · [All studies](https://github.com/Quant-Grade/Quant-Grade/blob/main/projects/README.md) · [RaveBear](https://github.com/Quant-Grade)
