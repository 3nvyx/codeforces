import random
from itertools import accumulate

import pytest
from lckit import check, fresh, load

mod = load(__file__)


def _best_by_prefix_sums(nums):
    """Independent oracle: sum(i..j) = prefix[j] - prefix[i-1], so for every j subtract the
    smallest prefix sum seen before it."""
    best = nums[0]
    lowest = 0                       # the empty prefix
    for p in accumulate(nums):
        best = max(best, p - lowest)
        lowest = min(lowest, p)
    return best


_rng = random.Random(61)
LARGE_MIXED = [_rng.randint(-10_000, 10_000) for _ in range(100_000)]     # defeats O(n^2)
LARGE_NEGATIVE = [_rng.randint(-10_000, -2) for _ in range(100_000)]
LARGE_NEGATIVE[70_000] = -1                                               # the unique maximum

CASES = [
    # (nums, expected)
    ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),
    ([5, 4, -1, 7, 8], 23),
    ([-3, -1, -2], -1),                  # all negative: the answer is not 0
    ([1], 1),
    ([-7], -7),                          # single negative element
    ([0, 0, 0], 0),
    ([-2, -1], -1),                      # breaks "best starts at 0"
    ([-1, 0, -2], 0),
    ([2, -1, 2], 3),                     # worth crossing a small negative
    ([2, -3, 2], 2),                     # not worth crossing; "add up the positives" gives 4
    ([8, -19, 5, -4, 20], 21),           # best run is at the end, after a reset
    ([-10_000] * 5, -10_000),
    ([10_000] * 100_000, 1_000_000_000), # largest possible answer
    (LARGE_NEGATIVE, -1),
    (LARGE_MIXED, _best_by_prefix_sums(LARGE_MIXED)),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_maximum_subarray(nums, expected):
    got = mod.Solution().maxSubArray(fresh(nums))
    check(got, expected, nums=nums)
