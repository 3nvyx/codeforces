import pytest
from lckit import check_unordered, fresh, load

mod = load(__file__)

# 50,000 numbers whose only valid pair is the last two elements:
# every other value is even and small, so no other pair can reach the (huge, even) target.
N = 50_000
BIG = [2 * i for i in range(N - 2)] + [100_000_001, 3]
BIG_TARGET = 100_000_004

CASES = [
    # (nums, target, expected indices in any order)
    ([2, 7, 11, 15], 9, [0, 1]),
    ([3, 2, 4], 6, [1, 2]),                 # must not use index 0 twice (3 + 3)
    ([3, 3], 6, [0, 1]),                    # equal values, different positions
    ([1, 5, 9, 14], 23, [2, 3]),
    ([-1, -2, -3, -4, -5], -8, [2, 4]),     # negatives
    ([0, 4, 3, 0], 0, [0, 3]),              # zeros
    ([-3, 4, 3, 90], 0, [0, 2]),            # mixed signs
    ([10**9, 5, -(10**9), 7], 12, [1, 3]),
    ([1, 2], 3, [0, 1]),                    # smallest input
    (BIG, BIG_TARGET, [N - 2, N - 1]),      # large: a pair-by-pair scan times out
]


@pytest.mark.parametrize("nums, target, expected", CASES)
def test_two_sum(nums, target, expected):
    got = mod.Solution().twoSum(fresh(nums), target)
    check_unordered(got, expected, nums=nums, target=target)
