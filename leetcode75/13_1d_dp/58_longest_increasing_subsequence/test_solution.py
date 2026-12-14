import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)

_rng = random.Random(58)
RANDOM_2500 = [_rng.randint(-10_000, 10_000) for _ in range(2500)]

# Fifty blocks of fifty values. Inside a block the values fall; from block to block they rise.
# An increasing subsequence can take at most one value per block: the answer is 50.
FALLING_BLOCKS = [100 * block + k for block in range(50) for k in range(49, -1, -1)]

# The values 0..49 repeated fifty times. Strictly increasing means at most 50 distinct values.
SAWTOOTH = list(range(50)) * 50

CASES = [
    # (nums, expected)
    ([10, 9, 2, 5, 3, 7, 101, 18], 4),
    ([0, 1, 0, 3, 2, 3], 4),
    ([7, 7, 7, 7], 1),                          # strictly increasing: equal values do not chain
    ([5], 1),
    ([1, 2, 3, 4, 5], 5),
    ([5, 4, 3, 2, 1], 1),
    ([2, 2, 3], 2),                             # using <= (or bisect_right) would say 3
    ([-10_000, 10_000], 2),                     # extremes of the value range
    ([4, 10, 4, 3, 8, 9], 3),                   # the best run (4, 8, 9) skips the early 10
    ([1, 3, 6, 7, 9, 4, 10, 5, 6], 6),          # 1, 3, 6, 7, 9, 10
    ([3, 5, 6, 2, 5, 4, 19, 5, 6, 7, 12], 6),   # greedy "take whatever is bigger" gets stuck on 19
    (list(range(2500)), 2500),                  # largest input, already sorted
    (list(range(2500, 0, -1)), 1),              # largest input, reversed
    (FALLING_BLOCKS, 50),
    (SAWTOOTH, 50),
    (RANDOM_2500, 0),                           # placeholder
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_longest_increasing_subsequence(nums, expected):
    got = mod.Solution().lengthOfLIS(fresh(nums))
    check(got, expected, nums=nums)
