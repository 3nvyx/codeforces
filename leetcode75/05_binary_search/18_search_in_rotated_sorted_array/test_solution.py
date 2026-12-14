import pytest
from lckit import check, fresh, load

mod = load(__file__)

# One million even numbers, rotated: [600000, 600002, ..., 1999998, 0, 2, ..., 599998].
# The first run has 700,000 values, so
#   value v >= 600_000 sits at index (v - 600_000) // 2
#   value v <  600_000 sits at index 700_000 + v // 2
# and odd targets are absent. The intended solution is O(log n); an O(n) scan is only a few
# milliseconds at this size, so these cases check correctness on big inputs, not speed.
BIG = list(range(600_000, 2_000_000, 2)) + list(range(0, 600_000, 2))

CASES = [
    # (nums, target, expected)
    ([4, 5, 6, 7, 0, 1, 2], 0, 4),
    ([4, 5, 6, 7, 0, 1, 2], 3, -1),
    ([1], 0, -1),
    ([1], 1, 0),
    ([1, 3], 3, 1),                        # not rotated, target is last
    ([3, 1], 1, 1),                        # lo == mid: "nums[lo] < nums[mid]" (no =) fails here
    ([3, 1], 3, 0),
    ([5, 1, 3], 5, 0),
    ([5, 1, 3], 3, 2),
    ([1, 2, 3, 4, 5, 6], 4, 3),            # not rotated at all
    ([4, 5, 6, 7, 8, 1, 2, 3], 8, 4),      # target is the largest value, right before the drop
    (BIG, 1_234_568, 317_284),             # in the first (large-value) run
    (BIG, 123_456, 761_728),               # in the second (small-value) run
    (BIG, 1_999_998, 699_999),             # last element before the drop
    (BIG, 123_457, -1),                    # odd: absent
]


@pytest.mark.parametrize("nums, target, expected", CASES)
def test_search_in_rotated_sorted_array(nums, target, expected):
    got = mod.Solution().search(fresh(nums), target)
    check(got, expected, nums=nums, target=target)
