"""Measure how well two raters agree.

python agreement.py sample.csv      CSV columns: item,rater_a,rater_b (integer scores)
"""

import csv
import sys
from collections import Counter
from pathlib import Path


def _check(a, b):
    if len(a) != len(b) or not a:
        raise ValueError("both raters need the same, non-zero number of scores")


def percent_agreement(a, b, tolerance=0):
    _check(a, b)
    return sum(abs(x - y) <= tolerance for x, y in zip(a, b)) / len(a)


def kappa(a, b, weights=None):
    """Cohen's kappa. weights: None, or "quadratic" for ordered scores.

    Returns None when both raters gave every item the same single score, because
    agreement beyond chance is undefined there.
    """
    _check(a, b)
    if weights not in (None, "quadratic"):
        raise ValueError("weights must be None or 'quadratic'")

    def cost(x, y):
        return (x - y) ** 2 if weights else int(x != y)

    n, count_a, count_b = len(a), Counter(a), Counter(b)
    observed = sum(cost(x, y) for x, y in zip(a, b)) / n
    expected = sum(count_a[x] * count_b[y] * cost(x, y) for x in count_a for y in count_b) / n ** 2
    return None if expected == 0 else 1 - observed / expected


def bias(a, b):
    """Mean of (rater_b - rater_a). Positive means rater B scores higher."""
    _check(a, b)
    return sum(y - x for x, y in zip(a, b)) / len(a)


def to_discuss(items, a, b, gap=2):
    return [(i, x, y) for i, x, y in zip(items, a, b) if abs(x - y) >= gap]


def main(argv):
    if len(argv) != 1:
        print(__doc__)
        return 2
    with Path(argv[0]).open(newline="", encoding="utf-8") as handle:
        data = list(csv.DictReader(handle))
    items = [r["item"] for r in data]
    a, b = [int(r["rater_a"]) for r in data], [int(r["rater_b"]) for r in data]

    def show(value):
        return "undefined" if value is None else f"{value:.3f}"

    print(f"items                  {len(items)}")
    print(f"exact agreement        {percent_agreement(a, b):.1%}")
    print(f"within one point       {percent_agreement(a, b, 1):.1%}")
    print(f"Cohen's kappa          {show(kappa(a, b))}")
    print(f"quadratic kappa        {show(kappa(a, b, 'quadratic'))}")
    print(f"bias (B minus A)       {bias(a, b):+.2f}")
    for item, x, y in to_discuss(items, a, b):
        print(f"discuss {item}: A={x} B={y}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
