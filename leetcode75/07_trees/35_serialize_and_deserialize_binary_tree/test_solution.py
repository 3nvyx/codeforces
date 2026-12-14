import random

import pytest
from lckit import build_tree, check, fail, load, tree_values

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


def wipe(root):
    """Destroy the original tree, so only the string can carry the information across."""
    stack = [root]
    while stack:
        node = stack.pop()
        if node:
            stack += [node.left, node.right]
            node.val, node.left, node.right = 12345, None, None


N = 1500
LEFT_CHAIN = [1] + [x for v in range(2, N + 1) for x in (v, None)][:-1]
RIGHT_CHAIN = [1] + [x for v in range(2, N + 1) for x in (None, v)]

CASES = [
    # the tree as a level-order list
    [1, 2, 3, None, None, 4, 5],
    [],
    [1],
    [1, 2],                                       # must come back as a LEFT child ...
    [1, None, 2],                                 # ... and this one as a RIGHT child
    [-1, -2, -3],                                 # the minus sign must survive
    [12, 3, 45],                                  # several digits: "12345" alone is ambiguous
    [1, 23, 45],
    [0, 0, 0, None, 0],                           # zeros and repeats
    [-1000, 1000, -1000, 1000],
    [5, 4, 7, 3, None, 2, None, -1, None, 9],
    [1, 1, None, 1, None, 1],
    LEFT_CHAIN,                                   # depth 1500
    RIGHT_CHAIN,
    [i % 2001 - 1000 for i in range(10_000)],     # the maximum size, complete tree
    random_tree(10_000, seed=297),
]


@pytest.mark.parametrize("values", CASES)
def test_serialize_and_deserialize_binary_tree(values):
    root = build_tree(values)
    data = mod.Codec().serialize(root)
    if not isinstance(data, str):
        fail(data, "serialize() must return a str", root=values)
    wipe(root)
    got = mod.Codec().deserialize(data)           # a different Codec object: no shared state
    shown = data if len(data) <= 200 else data[:200] + "..."
    check(tree_values(got), values, root=values, serialized=shown)
