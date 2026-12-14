import random

import pytest
from lckit import build_tree, check, fresh, load, tree_values

mod = load(__file__)


def random_tree(n, seed):
    """Level-order list of a random-shaped tree with n nodes, all values different."""
    rng = random.Random(seed)
    labels = iter(rng.sample(range(-3000, 3001), n))
    values, open_slots, placed = [next(labels)], 2, 1
    while placed < n:
        open_slots -= 1
        if open_slots == 0 or rng.random() < 0.7:   # forced when it is the last open slot
            values.append(next(labels))
            placed += 1
            open_slots += 2
        else:
            values.append(None)
    return values


def case(values):
    """(preorder, inorder, level-order) of the tree described by a level-order list."""
    root = build_tree(values)
    preorder, inorder, stack, node = [], [], [], root
    while stack or node:
        while node:
            preorder.append(node.val)
            stack.append(node)
            node = node.left
        node = stack.pop()
        inorder.append(node.val)
        node = node.right
    return preorder, inorder, tree_values(root)


N = 1500
LEFT_CHAIN = [1] + [x for v in range(2, N + 1) for x in (v, None)]
RIGHT_CHAIN = [1] + [x for v in range(2, N + 1) for x in (None, v)]
ZIGZAG = [1] + [x for v in range(2, N + 1) for x in ((v, None) if v % 2 == 0 else (None, v))]

CASES = [
    # (preorder, inorder, expected tree as a level-order list)
    ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7], [3, 9, 20, None, None, 15, 7]),
    ([-1], [-1], [-1]),
    ([1, 2], [2, 1], [1, 2]),                     # 2 is the left child
    ([1, 2], [1, 2], [1, None, 2]),               # same preorder, 2 is now the right child
    ([1, 2, 3], [2, 1, 3], [1, 2, 3]),
    ([1, 2, 3], [3, 2, 1], [1, 2, None, 3]),      # all left
    ([1, 2, 3], [1, 2, 3], [1, None, 2, None, 3]),  # all right
    ([1, 2, 3], [1, 3, 2], [1, None, 2, 3]),
    ([1, 2, 3], [2, 3, 1], [1, 2, None, None, 3]),
    ([-3000, 3000, 0], [3000, -3000, 0], [-3000, 3000, 0]),
    case([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13]),
    case(LEFT_CHAIN),                             # depth 1500
    case(RIGHT_CHAIN),
    case(ZIGZAG),
    case(random_tree(3000, seed=105)),            # the maximum size
]


@pytest.mark.parametrize("preorder, inorder, expected", CASES)
def test_construct_binary_tree_from_preorder_and_inorder_traversal(preorder, inorder, expected):
    got = mod.Solution().buildTree(fresh(preorder), fresh(inorder))
    check(tree_values(got), expected, preorder=preorder, inorder=inorder)
