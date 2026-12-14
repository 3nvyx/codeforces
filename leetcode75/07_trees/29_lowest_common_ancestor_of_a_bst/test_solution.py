from collections import deque

import pytest
from lckit import TreeNode, build_tree, fail, find_node, load

mod = load(__file__)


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


SMALL = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]
N = 100_000
BIG = balanced_bst(1, N)                 # root 50,000; its left child is 25,000 (range 1..49,999)
RIGHT_CHAIN = [1] + [x for v in range(2, 1501) for x in (None, v)]         # 1 -> 2 -> ... -> 1500
LEFT_CHAIN = [1500] + [x for v in range(1499, 0, -1) for x in (v, None)]   # 1500 -> 1499 -> ... -> 1

CASES = [
    # (tree as a level-order list, p value, q value, value of the expected node)
    (SMALL, 2, 8, 6),                    # one on each side of the root
    (SMALL, 2, 4, 2),                    # p is an ancestor of q: the answer is p itself
    ([2, 1], 2, 1, 2),
    (SMALL, 3, 5, 4),
    (SMALL, 0, 5, 2),
    (SMALL, 7, 9, 8),
    (SMALL, 8, 2, 6),                    # p > q: do not assume p is the smaller one
    (SMALL, 5, 3, 4),
    (SMALL, 9, 6, 6),                    # the root itself is one of the two nodes
    ([0, -5, 5, -8, -3], -8, -3, -5),    # negative values
    (RIGHT_CHAIN, 1499, 1500, 1499),
    (RIGHT_CHAIN, 1500, 1, 1),
    (LEFT_CHAIN, 1, 2, 2),
    (BIG, 1, N, 50_000),
    (BIG, 49_999, 1, 25_000),
    (BIG, 50_001, 50_000, 50_000),
]


@pytest.mark.parametrize("values, p, q, expected", CASES)
def test_lowest_common_ancestor_of_a_bst(values, p, q, expected):
    root = build_tree(values)
    got = mod.Solution().lowestCommonAncestor(root, find_node(root, p), find_node(root, q))
    if not isinstance(got, TreeNode):
        fail(got, f"the TreeNode whose value is {expected} (a node, not a number)",
             root=values, p=p, q=q)
    if got.val != expected:
        fail(got, f"TreeNode({expected})", root=values, p=p, q=q)
