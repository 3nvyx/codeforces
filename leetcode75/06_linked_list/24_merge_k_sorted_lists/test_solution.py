import random

import pytest
from lckit import build_list, check, list_values, load

mod = load(__file__)

_rng = random.Random(23)

# Large cases. LeetCode stops at 10,000 lists / 10,000 nodes, where even the O(N * k)
# approaches finish in about a second of Python; these go to 30,000 so the difference shows.
# 1. 30,000 one-node lists in ascending order. Merging them into the result one list at a
#    time re-walks the whole result on every merge (~450 million steps); scanning all k heads
#    for the smallest on every step is just as slow.
MANY_SINGLES = [[i // 3] for i in range(30_000)]
# 2. 15,000 two-node lists, one small and one large value each. Same trap for one-at-a-time
#    merging (~225 million steps).
MANY_PAIRS = [[i // 3, 5_000 + i // 3] for i in range(15_000)]
# 3. 20 lists of 500 random values each, with plenty of repeated values across lists.
WIDE = [sorted(_rng.randint(-10_000, 10_000) for _ in range(500)) for _ in range(20)]

CASES = [
    # (lists as plain values, values of the expected list)
    ([[1, 4, 5], [1, 3, 4], [2, 6]], [1, 1, 2, 3, 4, 4, 5, 6]),
    ([], []),                                      # no lists at all
    ([[]], []),                                    # one empty list (lists == [None])
    ([[], []], []),
    ([[1]], [1]),
    ([[], [1], [], [0, 2], []], [0, 1, 2]),        # empty lists mixed in: None must be skipped
    ([[2], [1]], [1, 2]),
    ([[1, 1], [1, 1], [1]], [1, 1, 1, 1, 1]),      # ties: a heap of (value, node) pairs crashes
    ([[-2, -1, -1], [-2, 0], [-1]], [-2, -2, -1, -1, -1, 0]),
    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    ([[5, 6], [3, 4], [1, 2]], [1, 2, 3, 4, 5, 6]),
    ([[-10_000, 10_000], [0]], [-10_000, 0, 10_000]),
    (MANY_SINGLES, [i // 3 for i in range(30_000)]),
    (MANY_PAIRS, sorted(v for vals in MANY_PAIRS for v in vals)),
    (WIDE, sorted(v for vals in WIDE for v in vals)),
]


@pytest.mark.parametrize("lists, expected", CASES)
def test_merge_k_sorted_lists(lists, expected):
    heads = [build_list(vals) for vals in lists]       # fresh linked lists for every case
    got = mod.Solution().mergeKLists(heads)
    check(list_values(got), expected, lists=lists)
