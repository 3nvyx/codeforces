import random

import pytest
from lckit import build_tree, check, load

mod = load(__file__)

rng = random.Random(124)
N = 30_000                               # the maximum size

# All negative: the best "path" is the single largest node.
ALL_NEGATIVE = [-rng.randint(1, 1000) for _ in range(N)]

# A complete tree stored like a heap (children of i are 2i+1 and 2i+2). Everything is negative
# except one path: from node 4 down its left edge, and from node 4 down its right edge. The
# positive nodes form one path that avoids the root, so the answer is the sum of the positives.
PLANTED = [-rng.randint(1, 1000) for _ in range(N)]
arm_left, arm_right = [4], [4]
while 2 * arm_left[-1] + 1 < N:
    arm_left.append(2 * arm_left[-1] + 1)
while 2 * arm_right[-1] + 2 < N:
    arm_right.append(2 * arm_right[-1] + 2)
for i in set(arm_left + arm_right):
    PLANTED[i] = rng.randint(1, 1000)
PLANTED_SUM = sum(v for v in PLANTED if v > 0)

CHAIN = [rng.randint(1, 1000) for _ in range(1500)]              # all positive: take everything
LEFT_CHAIN = [CHAIN[0]] + [x for v in CHAIN[1:] for x in (v, None)]

CASES = [
    # (tree as a level-order list, expected)
    ([1, 2, 3], 6),
    ([-10, 9, 20, None, None, 15, 7], 42),        # 15 + 20 + 7, the root is not on the path
    ([-3], -3),                                   # starting "best" at 0 gives 0
    ([2, -1], 2),                                 # a negative child is left out
    ([-2, -1], -1),
    ([-1, -2, -3], -1),                           # all negative: the best single node
    ([1, -2, 3], 4),
    ([1, -5, 2, None, None, None, 3], 6),         # 1 + 2 + 3: the -5 branch must count as 0, not -5
    ([10, -5, None, 20], 25),                     # 10 - 5 + 20: passing THROUGH a negative node pays off
    ([1, 10, 3, 20, 30], 60),                     # 20 + 10 + 30; using both children AND the parent gives 64
    ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 48),
    ([-10, 1, None, 2, None, 3], 6),              # the path stays inside the left subtree
    ([0], 0),
    ([1000, 1000, 1000], 3000),
    ([-1000, -1000, -1000], -1000),
    (LEFT_CHAIN, sum(CHAIN)),                     # depth 1500
    (ALL_NEGATIVE, max(ALL_NEGATIVE)),
    (PLANTED, PLANTED_SUM),
    ([1] * N, 29),                                # 15 levels: 14 nodes down each side plus the root
]


@pytest.mark.parametrize("values, expected", CASES)
def test_binary_tree_maximum_path_sum(values, expected):
    got = mod.Solution().maxPathSum(build_tree(values))
    check(got, expected, root=values)
