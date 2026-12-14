import pytest
from lckit import check, fresh, load

mod = load(__file__)

# Large inputs, built here outside the timed test. The intended solution is O(log n), but an
# O(n) scan is only a few milliseconds even at this size, so these cases cannot tell the two
# apart; they check that the binary search is right on big inputs (no off-by-one, no endless
# loop).
BIG_ROTATED = list(range(300_000, 1_000_000)) + list(range(-5, 300_000))   # minimum -5
BIG_SORTED = list(range(-50_000, 50_000))                                  # not rotated
BIG_LAST = list(range(1, 100_000)) + [0]                                   # minimum is last

CASES = [
    # (nums, expected)
    ([3, 4, 5, 1, 2], 1),
    ([4, 5, 6, 7, 0, 1, 2], 0),
    ([11, 13, 15, 17], 11),            # not rotated: comparing with nums[lo] goes wrong here
    ([1], 1),
    ([2, 1], 1),
    ([1, 2], 1),
    ([2, 3, 1], 1),                    # minimum at the last index
    ([3, 1, 2], 1),                    # minimum in the middle
    ([5, 1, 2, 3, 4], 1),              # rotated by one
    ([2, 3, 4, 5, 1], 1),              # rotated by n - 1
    ([-3, -2, -1, -5, -4], -5),        # negatives
    ([5000, -5000], -5000),
    (BIG_ROTATED, -5),
    (BIG_SORTED, -50_000),
    (BIG_LAST, 0),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_find_minimum_in_rotated_sorted_array(nums, expected):
    got = mod.Solution().findMin(fresh(nums))
    check(got, expected, nums=nums)
