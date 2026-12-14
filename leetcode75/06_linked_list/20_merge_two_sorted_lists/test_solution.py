import random

import pytest
from lckit import build_list, check, list_values, load

mod = load(__file__)

_rng = random.Random(21)

# Both lists at the maximum size (50 nodes each), many repeated values.
MAX_A = sorted(_rng.randint(-100, 100) for _ in range(50))
MAX_B = sorted(_rng.randint(-100, 100) for _ in range(50))

CASES = [
    # (values of list1, values of list2, values of the expected list)
    ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
    ([], [], []),
    ([], [0], [0]),
    ([0], [], [0]),
    ([1], [1], [1, 1]),
    ([2], [1], [1, 2]),                            # the head comes from list2
    ([1, 2, 3], [4, 5, 6], [1, 2, 3, 4, 5, 6]),    # no interleaving: list1 runs out first
    ([4, 5, 6], [1, 2, 3], [1, 2, 3, 4, 5, 6]),    # the other way round
    ([5], [1, 2, 3, 4], [1, 2, 3, 4, 5]),          # leftover of list2 is empty, list1's is not
    ([1, 1, 1], [1, 1], [1, 1, 1, 1, 1]),          # duplicates are all kept
    ([-100, -3, 0], [-100, 100], [-100, -100, -3, 0, 100]),
    ([1, 3, 5, 7, 9], [2, 4], [1, 2, 3, 4, 5, 7, 9]),   # long tail must be attached
    (MAX_A, MAX_B, sorted(MAX_A + MAX_B)),
]


@pytest.mark.parametrize("vals1, vals2, expected", CASES)
def test_merge_two_sorted_lists(vals1, vals2, expected):
    list1, list2 = build_list(vals1), build_list(vals2)     # fresh lists for every case
    got = mod.Solution().mergeTwoLists(list1, list2)
    check(list_values(got), expected, list1=vals1, list2=vals2)
