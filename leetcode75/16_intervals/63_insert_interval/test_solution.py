import pytest
from lckit import check, fresh, load

mod = load(__file__)


def _as_lists(got):
    """LeetCode accepts tuples where it expects lists; do the same here."""
    if isinstance(got, (list, tuple)) and all(isinstance(iv, (list, tuple)) for iv in got):
        return [list(iv) for iv in got]
    return got


# 10,000 intervals [0,5], [10,15], ..., [99990,99995]
LARGE = [[10 * i, 10 * i + 5] for i in range(10_000)]
# [25003, 74998] overlaps intervals 2500..7499 and nothing else
LARGE_MERGED = LARGE[:2500] + [[25_000, 74_998]] + LARGE[7500:]

CASES = [
    # (intervals, newInterval, expected)
    ([[1, 3], [6, 9]], [2, 5], [[1, 5], [6, 9]]),
    ([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8], [[1, 2], [3, 10], [12, 16]]),
    ([], [5, 7], [[5, 7]]),                                   # empty list
    ([[3, 5]], [7, 8], [[3, 5], [7, 8]]),                     # goes at the end
    ([[3, 5]], [0, 1], [[0, 1], [3, 5]]),                     # goes at the front
    ([[1, 2], [5, 6]], [3, 4], [[1, 2], [3, 4], [5, 6]]),     # fits in a gap, no merging
    ([[1, 5]], [2, 3], [[1, 5]]),                             # swallowed by an existing interval
    ([[1, 2], [4, 5], [7, 8]], [0, 10], [[0, 10]]),           # swallows everything
    ([[1, 3], [6, 9]], [3, 6], [[1, 9]]),                     # touches on both sides: `<` vs `<=`
    ([[2, 4], [6, 8]], [0, 2], [[0, 4], [6, 8]]),             # touches the first one from the left
    ([[2, 4], [6, 8]], [8, 9], [[2, 4], [6, 9]]),             # touches the last one from the right
    ([[1, 2], [6, 7]], [4, 4], [[1, 2], [4, 4], [6, 7]]),     # zero-length new interval
    ([[1, 10], [12, 13]], [2, 3], [[1, 10], [12, 13]]),       # merged end must be max(), not new end
    (LARGE, [25_003, 74_998], LARGE_MERGED),                  # large: merges 5,000 intervals
    (LARGE, [99_998, 100_000], LARGE + [[99_998, 100_000]]),  # large: appended after everything
]


@pytest.mark.parametrize("intervals, new_interval, expected", CASES)
def test_insert_interval(intervals, new_interval, expected):
    got = mod.Solution().insert(fresh(intervals), fresh(new_interval))
    check(_as_lists(got), expected, intervals=intervals, newInterval=new_interval)
