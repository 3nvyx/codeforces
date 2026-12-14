import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)


def _large():
    """100,000 values from {1, -1} with twenty 2s mixed in: no zeros, products stay small."""
    rng = random.Random(238)
    nums = [rng.choice((1, -1)) for _ in range(100_000)]
    for pos in rng.sample(range(100_000), 20):
        nums[pos] = 2
    total = 1
    for x in nums:
        total *= x
    # Division is fine for *checking*: there are no zeros and every value divides the total.
    return nums, [total // x for x in nums]


BIG, BIG_EXPECTED = _large()
BIG_ZERO = [1] * 100_000
BIG_ZERO[70_000] = 0
BIG_ZERO_EXPECTED = [0] * 100_000
BIG_ZERO_EXPECTED[70_000] = 1

CASES = [
    # (nums, expected)
    ([1, 2, 3, 4], [24, 12, 8, 6]),
    ([-1, 1, 0, -3, 3], [0, 0, 9, 0, 0]),
    ([2, 3], [3, 2]),
    ([0, 0], [0, 0]),
    ([5, 0], [0, 5]),
    ([0, 1, 2, 3], [6, 0, 0, 0]),           # single zero at the front
    ([1, 2, 3, 0], [0, 0, 0, 6]),           # single zero at the back
    ([0, 4, 0], [0, 0, 0]),                 # two zeros: everything is zero
    ([-1, -2, -3], [6, 3, 2]),              # sign handling
    ([1, 1, 1, 1], [1, 1, 1, 1]),
    ([-30, 30, -30, 30], [-27000, 27000, -27000, 27000]),
    (BIG, BIG_EXPECTED),                    # large: recomputing each product is O(n^2)
    (BIG_ZERO, BIG_ZERO_EXPECTED),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_product_of_array_except_self(nums, expected):
    got = mod.Solution().productExceptSelf(fresh(nums))
    check(got, expected, nums=nums)
