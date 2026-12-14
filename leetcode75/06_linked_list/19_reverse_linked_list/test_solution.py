import random

import pytest
from lckit import build_list, check, list_values, load

mod = load(__file__)

_rng = random.Random(206)

# 1,500 nodes: long enough to be a real test, short enough for a recursive solution.
LONG = [_rng.randint(-5000, 5000) for _ in range(1_500)]

CASES = [
    # (values of the input list, values of the expected list)
    ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
    ([1, 2], [2, 1]),
    ([], []),                              # empty list: head is None
    ([7], [7]),
    ([1, 2, 3], [3, 2, 1]),
    ([4, 4, 4], [4, 4, 4]),
    ([1, 2, 2, 1], [1, 2, 2, 1]),          # a palindrome reads the same reversed
    ([-5000, 0, 5000], [5000, 0, -5000]),
    ([3, 1, 2, 1], [1, 2, 1, 3]),
    (LONG, LONG[::-1]),
]


@pytest.mark.parametrize("vals, expected", CASES)
def test_reverse_linked_list(vals, expected):
    head = build_list(vals)                # a fresh linked list for every case
    got = mod.Solution().reverseList(head)
    check(list_values(got), expected, head=vals)
