# rater-agreement

Measures how consistently two people, or a person and an AI judge, score the same items.

| Measure | What it tells you |
|---|---|
| Exact agreement | How often the scores are identical |
| Within one point | How often they're close, for 1–5 scales |
| Cohen's kappa | Agreement beyond what chance would give |
| Quadratic kappa | The same, but a 1-versus-5 miss counts far more than 4-versus-5 |
| Bias | Whether one rater is systematically more generous |
| Discuss list | Items two or more points apart, to review together |

## Why not just use percent agreement?

If 9 of 10 items are "good" and a rater marks everything "good", agreement is 90% but kappa
is 0: the rater isn't telling items apart. A unit test covers exactly this case.

## Run it

Python 3.10+, standard library only.

```bash
python agreement.py sample.csv
python -m unittest -v
```

On the sample data, exact agreement is 58.3% but quadratic kappa is 0.820: the raters often
differ by one point and rarely by more.

## Limits

- Two raters, no missing scores.
- Kappa is undefined when both raters give every item the same single score, and the tool says so.
- The sample has 12 constructed items. Use many more for a real decision.

Maintained by Mamta. Drafted with AI assistance.
