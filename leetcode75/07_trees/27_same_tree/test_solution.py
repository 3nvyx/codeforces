import random

import pytest
from lckit import build_tree, check, load

mod = load(__file__)


def random_tree(n, seed, lo=-10_000, hi=10_000):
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


BIG = random_tree(100, seed=100)                      # the maximum size
BIG_OTHER_LEAF = BIG[:-1] + [BIG[-1] + 1]             # only the very last node's value differs
BIG_MISSING_LEAF = BIG[:-1]                           # the very last node is missing

CASES = [
    # (p, q, expected) with both trees as level-order lists
    ([1, 2, 3], [1, 2, 3], True),
    ([1, 2], [1, None, 2], False),                    # same values, child on the other side
    ([1, 2, 1], [1, 1, 2], False),                    # same shape, values swapped
    ([], [], True),
    ([], [1], False),
    ([1], [], False),
    ([1], [1], True),
    ([1], [2], False),
    ([2, 1], [1, None, 2], False),                    # same inorder (1, 2): comparing sorted output fails
    ([1, 2, None, 3], [1, None, 2, 3], False),        # same preorder (1, 2, 3) without gap markers
    ([1, 1], [1, None, 1], False),                    # every traversal reads 1, 1 for both trees
    ([1, 2, 3, 4], [1, 2, 3], False),                 # p has one extra leaf
    ([1, 2, 3], [1, 2, 3, None, None, None, 4], False),  # q has one extra leaf
    ([-10_000, 10_000], [-10_000, 10_000], True),
    ([0, 0, 0], [0, 0], False),
    (BIG, BIG, True),
    (BIG, BIG_OTHER_LEAF, False),
    (BIG_MISSING_LEAF, BIG, False),
]


@pytest.mark.parametrize("p, q, expected", CASES)
def test_same_tree(p, q, expected):
    got = mod.Solution().isSameTree(build_tree(p), build_tree(q))
    check(got, expected, p=p, q=q)
