import pytest
from lckit import check, fresh, load

mod = load(__file__)

CASES = [
    # (nums, expected)
    ([1, 2, 3, 1], True),
    ([1, 2, 3, 4], False),
    ([7], False),
    ([1, 1], True),
    ([0, -1, 5, -1], True),
    ([10**9, -(10**9)], False),
    ([3, 3, 3, 3], True),
    ([1, 2, 3, 4, 5, 6, 7, 8, 9, 1], True),      # duplicate is first and last
    (list(range(100_000)), False),               # large, all distinct
    (list(range(100_000)) + [99_999], True),     # large, duplicate at the very end
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_contains_duplicate(nums, expected):
    got = mod.Solution().containsDuplicate(fresh(nums))
    check(got, expected, nums=nums)
