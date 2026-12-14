import random

import pytest
from lckit import build_tree, check, load, tree_values

mod = load(__file__)


def random_tree(n, seed, lo=-100, hi=100):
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


def mirrored(values):
    """Expected answer for a big tree, computed with an explicit stack (no recursion)."""
    root = build_tree(values)
    stack = [root]
    while stack:
        node = stack.pop()
        if node:
            node.left, node.right = node.right, node.left
            stack += [node.left, node.right]
    return tree_values(root)


BIG = random_tree(100, seed=226)                      # the maximum size
LEFT_CHAIN = [1] + [x for v in range(2, 101) for x in (v, None)][:-1]
RIGHT_CHAIN = [1] + [x for v in range(2, 101) for x in (None, v)]

CASES = [
    # (tree as a level-order list, inverted tree as a level-order list)
    ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
    ([2, 1, 3], [2, 3, 1]),
    ([], []),
    ([1], [1]),
    ([1, 2], [1, None, 2]),                            # a lone left child moves to the right
    ([1, None, 2], [1, 2]),
    ([1, 2, 3, 4, 5, 6, 7], [1, 3, 2, 7, 6, 5, 4]),    # swapping only at the root gives 1,3,2,6,7,4,5
    ([1, 2, 3, 4, None, None, 5], [1, 3, 2, 5, None, None, 4]),
    ([1, 2, None, 3, None, 4], [1, None, 2, None, 3, None, 4]),
    ([-100, 100, -100, 0, 0], [-100, -100, 100, None, None, 0, 0]),
    ([7, 7, 7, None, 7], [7, 7, 7, None, None, 7]),    # equal values: only the shape tells
    (LEFT_CHAIN, RIGHT_CHAIN),                         # 100 nodes, depth 100
    (BIG, mirrored(BIG)),
]


@pytest.mark.parametrize("values, expected", CASES)
def test_invert_binary_tree(values, expected):
    got = mod.Solution().invertTree(build_tree(values))
    check(tree_values(got), expected, root=values)
