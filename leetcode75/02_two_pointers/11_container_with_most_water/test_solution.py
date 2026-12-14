import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)


def _best_area(height):
    """Independent answer for the large cases, O(n + tallest line), no two pointers.

    For a water level h, the widest container able to hold it runs from the leftmost line
    of height >= h to the rightmost line of height >= h. Try every level.
    """
    top = max(height)
    first = [None] * (top + 1)          # first[h] / last[h]: outermost lines of height exactly h
    last = [None] * (top + 1)
    for i, h in enumerate(height):
        if first[h] is None:
            first[h] = i
        last[h] = i
    best = 0
    leftmost, rightmost = len(height), -1
    for h in range(top, 0, -1):         # lower the level: more and more lines qualify
        if first[h] is not None:
            leftmost = min(leftmost, first[h])
            rightmost = max(rightmost, last[h])
        best = max(best, h * (rightmost - leftmost))
    return best


_rng = random.Random(11)
N = 100_000

BIG_RANDOM = [_rng.randint(0, 10_000) for _ in range(N)]
BIG_FLAT = [10_000] * N                                   # best pair is the two ends
BIG_TENT = [min(i, N - 1 - i) // 5 for i in range(N)]     # rises to the middle, then falls

CASES = [
    # (height, expected)
    ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
    ([1, 1], 1),
    ([1, 2, 4, 3], 4),                         # the two tallest lines are not the answer
    ([4, 3, 2, 1, 4], 16),
    ([1, 2, 1], 2),
    ([0, 0], 0),
    ([5, 0], 0),                               # a line of height 0 holds nothing
    ([2, 1], 1),
    ([2, 3, 4, 5, 18, 17, 6], 17),             # narrow but tall beats wide but low
    ([1, 3, 2, 5, 25, 24, 5], 24),
    ([10, 1, 1, 1, 1, 1, 1, 1, 1, 10], 90),    # wide wins: the ends
    ([1, 1000, 1000, 1], 1000),
    (BIG_RANDOM, _best_area(BIG_RANDOM)),      # O(n^2) pair checking: ~5 billion pairs
    (BIG_FLAT, 10_000 * (N - 1)),
    (BIG_TENT, _best_area(BIG_TENT)),
]


@pytest.mark.parametrize("height, expected", CASES)
def test_container_with_most_water(height, expected):
    got = mod.Solution().maxArea(fresh(height))
    check(got, expected, height=height)
