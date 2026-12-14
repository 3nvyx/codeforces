import random

import pytest
from lckit import check_unordered, fresh, load

mod = load(__file__)


def _as_lists(got):
    """LeetCode accepts tuples where it expects lists; do the same here."""
    if isinstance(got, (list, tuple)) and all(isinstance(iv, (list, tuple)) for iv in got):
        return [list(iv) for iv in got]
    return got


_rng = random.Random(64)

# 50,000 intervals with gaps between them: nothing merges. Comparing every pair is over a
# billion checks, which is what this case is here to catch.
LARGE_DISJOINT = [[4 * i, 4 * i + 2] for i in range(50_000)]
_rng.shuffle(LARGE_DISJOINT)

# 50,000 intervals [i, i+1]: each touches the next, so they all collapse into one.
LARGE_CHAIN = [[i, i + 1] for i in range(50_000)]
_rng.shuffle(LARGE_CHAIN)

# 16,666 separate groups of three that each merge into [10k, 10k+8]:
# [10k, 10k+4] overlaps [10k+3, 10k+8], and [10k+1, 10k+2] is swallowed.
_GROUPS = 16_666
LARGE_GROUPS = []
for _k in range(_GROUPS):
    LARGE_GROUPS += [[10 * _k, 10 * _k + 4], [10 * _k + 3, 10 * _k + 8], [10 * _k + 1, 10 * _k + 2]]
_rng.shuffle(LARGE_GROUPS)

CASES = [
    # (intervals, expected)  -- expected may come back in any order
    ([[1, 3], [2, 6], [8, 10], [15, 18]], [[1, 6], [8, 10], [15, 18]]),
    ([[1, 4], [4, 5]], [[1, 5]]),                              # touching endpoints merge
    ([[2, 3], [4, 5], [1, 10]], [[1, 10]]),                    # one interval swallows the others
    ([[1, 4]], [[1, 4]]),                                      # single interval
    ([[1, 4], [0, 4]], [[0, 4]]),                              # unsorted input
    ([[1, 4], [2, 3]], [[1, 4]]),                              # contained: end must be max(), not the later end
    ([[1, 2], [3, 4], [5, 6]], [[1, 2], [3, 4], [5, 6]]),      # 2 and 3 are neighbours, not shared: no merge
    ([[4, 5], [1, 2], [2, 3], [3, 4]], [[1, 5]]),              # a chain, given out of order
    ([[1, 10], [2, 3], [4, 5], [11, 12]], [[1, 10], [11, 12]]),
    ([[5, 5], [5, 5]], [[5, 5]]),                              # duplicates, zero length
    ([[2, 3], [5, 6], [1, 7], [8, 9], [0, 0]], [[0, 0], [1, 7], [8, 9]]),
    ([[0, 1_000_000], [500, 600], [999_999, 1_000_000]], [[0, 1_000_000]]),
    (LARGE_DISJOINT, [[4 * i, 4 * i + 2] for i in range(50_000)]),
    (LARGE_CHAIN, [[0, 50_000]]),
    (LARGE_GROUPS, [[10 * k, 10 * k + 8] for k in range(_GROUPS)]),
]


@pytest.mark.parametrize("intervals, expected", CASES)
def test_merge_intervals(intervals, expected):
    got = mod.Solution().merge(fresh(intervals))
    check_unordered(_as_lists(got), expected, intervals=intervals)
