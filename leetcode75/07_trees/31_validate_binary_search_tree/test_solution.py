from collections import deque

import pytest
from lckit import build_tree, check, load

mod = load(__file__)

INT_MIN, INT_MAX = -2**31, 2**31 - 1


def balanced_bst(lo, hi):
    """Level-order list of a balanced BST holding lo..hi; each subtree's root is its midpoint."""
    out, queue = [], deque([(lo, hi)])
    while queue:
        a, b = queue.popleft()
        if a > b:
            out.append(None)
            continue
        mid = (a + b) // 2
        out.append(mid)
        queue.append((a, mid - 1))
        queue.append((mid + 1, b))
    return out


BIG = balanced_bst(1, 10_000)            # valid; the root is 5,000
# 4,999 is the largest value of the root's left subtree and hangs as a right child deep down.
# Turning it into 5,001 keeps it bigger than its parent, but it is now bigger than the root.
BIG_DEEP_VIOLATION = [5001 if v == 4999 else v for v in BIG]

N = 1500
RIGHT_CHAIN = [1] + [x for v in range(2, N + 1) for x in (None, v)]        # 1 -> 2 -> ... -> N
LEFT_CHAIN = [N] + [x for v in range(N - 1, 0, -1) for x in (v, None)]     # N -> ... -> 1
RIGHT_CHAIN_REPEAT = RIGHT_CHAIN + [None, N]                               # ends ... -> N -> N

CASES = [
    # (tree as a level-order list, expected)
    ([2, 1, 3], True),
    ([5, 1, 4, None, None, 3, 6], False),         # 4 on the right of 5
    ([1], True),
    ([1, 1], False),                              # equal on the left: must be strictly smaller
    ([1, None, 1], False),                        # equal on the right: must be strictly larger
    ([5, 4, 6, None, None, 3, 7], False),         # 3 < 6 is fine locally, but it sits right of 5
    ([10, 5, 15, 2, 12], False),                  # 12 > 5 is fine locally, but it sits left of 10
    ([5, 3, 7, None, 5], False),                  # a deep node EQUAL to an ancestor
    ([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13], True),
    ([3, 1, 5, 0, 2, 4, 6], True),
    ([0, -1], True),
    ([INT_MAX], True),                            # breaks "val < 2**31 - 1" sentinel bounds
    ([INT_MIN], True),                            # breaks "prev = -2**31" sentinels
    ([INT_MIN, None, INT_MAX], True),
    ([INT_MAX, INT_MIN], True),
    ([INT_MAX, None, INT_MAX], False),
    ([INT_MIN, INT_MIN], False),
    (RIGHT_CHAIN, True),
    (LEFT_CHAIN, True),
    (RIGHT_CHAIN_REPEAT, False),
    (BIG, True),
    (BIG_DEEP_VIOLATION, False),
]


@pytest.mark.parametrize("values, expected", CASES)
def test_validate_binary_search_tree(values, expected):
    got = mod.Solution().isValidBST(build_tree(values))
    check(got, expected, root=values)
