import random
from collections import deque

import pytest
from lckit import build_tree, check, load, tree_values

mod = load(__file__)


def random_tree(n, seed, lo, hi):
    """Level-order list (LeetCode format) of a random-shaped tree with n nodes."""
    rng = random.Random(seed)
    values, open_slots, placed = [rng.randint(lo, hi)], 2, 1
    while placed < n:
        open_slots -= 1
        if open_slots == 0 or rng.random() < 0.7:   # forced when it is the last open slot
            values.append(rng.randint(lo, hi))
            placed += 1
            open_slots += 2
        else:
            values.append(None)
    return values


def subtrees(values):
    """Level-order list of the subtree under every node, in BFS order of the nodes."""
    queue = deque([build_tree(values)])
    while queue:
        node = queue.popleft()
        yield tree_values(node)
        queue.extend(child for child in (node.left, node.right) if child)


def right_chain(vals):
    return [vals[0]] + [x for v in vals[1:] for x in (None, v)]


def size(values):
    return sum(v is not None for v in values)


# 2,000 nodes with values 0..3 only, so plenty of nodes share a value with the subtree's root.
BIG = random_tree(2000, seed=572, lo=0, hi=3)
BIG_SUB = next(s for s in subtrees(BIG) if 200 <= size(s) <= 1000)     # really inside BIG
BIG_SUB_ALTERED = BIG_SUB[:-1] + [9]             # same shape, but 9 appears nowhere in BIG

ONES = right_chain([1] * 1000)                   # 1 -> 1 -> 1 -> ... (1,000 nodes)
ONES_TAIL = right_chain([1] * 300)               # matches the last 300 nodes of ONES
ONES_THEN_TWO = right_chain([1] * 299 + [2])     # almost matches everywhere, never fully

CASES = [
    # (root, subRoot, expected) with both trees as level-order lists
    ([3, 4, 5, 1, 2], [4, 1, 2], True),
    ([3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2], False),  # extra node under the 2
    ([1], [1], True),
    ([1], [2], False),
    ([1, 2, 3], [1, 2, 3], True),                 # a tree is a subtree of itself
    ([1, 2, 3], [3], True),                       # a single leaf
    ([1, 2, 3], [1, 2], False),                   # top matches, but a subtree keeps ALL descendants
    ([1, 2, 3], [2, 3], False),
    ([12], [2], False),                           # "12" contains "2": naive string matching says True
    ([1, 23], [3], False),                        # same trap one level down ("23" ends with "3")
    ([1, 23, 3], [3], True),
    ([1, 1], [1], True),                          # first value match fails, a later one succeeds
    ([3, 4, 5, 1, None, 2], [3, 1, 2], False),    # right values, wrong links
    ([4, 1, None, None, 2], [4, 1, 2], False),    # same preorder 4,1,2, different shape
    ([-10_000, 10_000, -10_000], [-10_000], True),
    (ONES, ONES_TAIL, True),
    (ONES, ONES_THEN_TWO, False),
    (BIG, BIG_SUB, True),
    (BIG, BIG_SUB_ALTERED, False),
]


@pytest.mark.parametrize("root, sub_root, expected", CASES)
def test_subtree_of_another_tree(root, sub_root, expected):
    got = mod.Solution().isSubtree(build_tree(root), build_tree(sub_root))
    check(got, expected, root=root, subRoot=sub_root)
