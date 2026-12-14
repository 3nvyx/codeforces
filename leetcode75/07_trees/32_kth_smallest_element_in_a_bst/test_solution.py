from collections import deque

import pytest
from lckit import build_tree, check, load

mod = load(__file__)


def balanced_bst(lo, hi, step=1):
    """Level-order list of a balanced BST holding step*lo .. step*hi."""
    out, queue = [], deque([(lo, hi)])
    while queue:
        a, b = queue.popleft()
        if a > b:
            out.append(None)
            continue
        mid = (a + b) // 2
        out.append(mid * step)
        queue.append((a, mid - 1))
        queue.append((mid + 1, b))
    return out


SECOND = [5, 3, 6, 2, 4, None, None, 1]
N = 1500
RIGHT_CHAIN = [0] + [x for v in range(1, N) for x in (None, v)]              # 0 -> 1 -> ... -> 1499
LEFT_CHAIN = [N - 1] + [x for v in range(N - 2, -1, -1) for x in (v, None)]  # 1499 -> ... -> 0
BIG = balanced_bst(0, 9_999)             # values 0..9999, so the k-th smallest is k - 1
SPREAD = balanced_bst(0, 2_999, step=3)  # values 0, 3, 6, ...: the k-th smallest is 3 * (k - 1)

CASES = [
    # (tree as a level-order list, k, expected)
    ([3, 1, 4, None, 2], 1, 1),
    (SECOND, 3, 3),
    ([1], 1, 1),
    ([2, 1], 2, 2),
    ([2, 1, 3], 3, 3),                   # k = n: the largest value
    (SECOND, 6, 6),
    (SECOND, 1, 1),                      # the smallest is the deepest left node, not the root
    ([1, 0], 1, 0),                      # the answer is 0: "if result:" style checks drop it
    ([0], 1, 0),
    ([40, 10, 9000, None, 25, 300, 10_000], 4, 300),   # values are not 1..n
    (RIGHT_CHAIN, 1, 0),
    (RIGHT_CHAIN, N, N - 1),
    (LEFT_CHAIN, 1, 0),                  # the answer is at depth 1500
    (BIG, 1, 0),
    (BIG, 5_000, 4_999),
    (BIG, 10_000, 9_999),
    (SPREAD, 1_234, 3 * 1_233),
]


@pytest.mark.parametrize("values, k, expected", CASES)
def test_kth_smallest_element_in_a_bst(values, k, expected):
    got = mod.Solution().kthSmallest(build_tree(values), k)
    check(got, expected, root=values, k=k)
