import random

import pytest
from lckit import build_tree, check, load

mod = load(__file__)


def random_tree(n, seed, lo=-1000, hi=1000):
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


def levels_of(values):
    """Expected answer read straight off the level-order list, without building a tree."""
    if not values:
        return []
    levels, i = [[values[0]]], 1
    while i < len(values):
        level = []
        for _ in range(2 * len(levels[-1])):        # two child slots per node of the last level
            if i < len(values):
                if values[i] is not None:
                    level.append(values[i])
                i += 1
        if not level:
            break
        levels.append(level)
    return levels


N = 1500
CHAIN_VALUES = [i % 2001 - 1000 for i in range(N)]
LEFT_CHAIN = [CHAIN_VALUES[0]] + [x for v in CHAIN_VALUES[1:] for x in (v, None)]
RIGHT_CHAIN = [CHAIN_VALUES[0]] + [x for v in CHAIN_VALUES[1:] for x in (None, v)]
COMPLETE = [i % 2001 - 1000 for i in range(2000)]      # the maximum size, no gaps
COMPLETE_LEVELS = [COMPLETE[2**d - 1: 2**(d + 1) - 1] for d in range(11)]   # 1, 2, 4, ... nodes
BIG = random_tree(2000, seed=102)

CASES = [
    # (tree as a level-order list, expected list of levels)
    ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
    ([1], [[1]]),
    ([], []),
    ([1, 2, 3, 4, 5, 6, 7], [[1], [2, 3], [4, 5, 6, 7]]),      # each level left to right
    ([1, 2, 3, 4, None, None, 5], [[1], [2, 3], [4, 5]]),      # gaps do not appear in the output
    ([1, 2, None, 3, None, 4], [[1], [2], [3], [4]]),
    ([1, None, 2, None, 3], [[1], [2], [3]]),
    ([1, 2, 3, None, 4, 5, None, 6, None, None, 7], [[1], [2, 3], [4, 5], [6, 7]]),
    ([-1000, 1000, -1000], [[-1000], [1000, -1000]]),
    ([5, 5, 5, 5], [[5], [5, 5], [5]]),                        # duplicates are kept
    (LEFT_CHAIN, [[v] for v in CHAIN_VALUES]),                 # depth 1500
    (RIGHT_CHAIN, [[v] for v in CHAIN_VALUES]),
    (COMPLETE, COMPLETE_LEVELS),
    (BIG, levels_of(BIG)),
]


@pytest.mark.parametrize("values, expected", CASES)
def test_binary_tree_level_order_traversal(values, expected):
    got = mod.Solution().levelOrder(build_tree(values))
    check(got, expected, root=values)
