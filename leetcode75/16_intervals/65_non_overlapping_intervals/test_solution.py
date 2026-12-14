import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)

_rng = random.Random(65)

# 10,000 clusters side by side, 10 intervals each. Cluster k lives inside [b, b+10] with
# b = -50000 + 10k; every interval in it starts at b+4 or earlier and ends at b+6 or later, so
# all 10 overlap one another and exactly one per cluster can stay. Neighbouring clusters touch
# at most. Best possible: keep 10,000, remove 90,000.
LARGE_CLUSTERS = []
for _k in range(10_000):
    _b = -50_000 + 10 * _k
    for _ in range(10):
        LARGE_CLUSTERS.append([_b + _rng.randint(0, 4), _b + _rng.randint(6, 10)])
_rng.shuffle(LARGE_CLUSTERS)

# 100,000 unit intervals end to end: they only touch, so nothing is removed. An O(n^2) DP
# ("longest chain ending here") needs ~5 billion steps on this.
LARGE_CHAIN = [[i, i + 1] for i in range(-50_000, 50_000)]
_rng.shuffle(LARGE_CHAIN)

CASES = [
    # (intervals, expected)
    ([[1, 2], [2, 3], [3, 4], [1, 3]], 1),
    ([[1, 2], [1, 2], [1, 2]], 2),                       # duplicates overlap each other
    ([[1, 2], [2, 3]], 0),                               # touching is not overlapping
    ([[1, 5]], 0),                                       # single interval
    ([[1, 100], [2, 3], [4, 5], [6, 7]], 1),             # "keep the earliest start" removes 3
    ([[1, 10], [2, 3], [4, 5]], 1),                      # "count overlapping pairs" says 2
    ([[5, 6], [1, 2], [3, 4]], 0),                       # unsorted, nothing overlaps
    ([[1, 100], [11, 22], [1, 11], [2, 12]], 2),
    ([[0, 2], [1, 3], [2, 4], [3, 5], [4, 6]], 2),       # a staircase: keep every other one
    ([[1, 10], [2, 9], [3, 8], [4, 7]], 3),              # nested: only one survives
    ([[-10, -5], [-7, -3], [-5, 0]], 1),                 # negative coordinates
    ([[1, 4], [2, 3], [3, 6]], 1),                       # keep the short one in the middle
    ([[-50_000, 50_000], [-50_000, -49_999], [49_999, 50_000]], 1),   # extremes of the range
    (LARGE_CLUSTERS, 90_000),
    (LARGE_CHAIN, 0),
]


@pytest.mark.parametrize("intervals, expected", CASES)
def test_non_overlapping_intervals(intervals, expected):
    got = mod.Solution().eraseOverlapIntervals(fresh(intervals))
    check(got, expected, intervals=intervals)
