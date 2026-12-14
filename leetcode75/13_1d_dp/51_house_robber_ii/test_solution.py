import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)

_rng = random.Random(51)
RANDOM_100 = [_rng.randint(0, 1000) for _ in range(100)]

CASES = [
    # (nums, expected)
    ([2, 3, 2], 3),
    ([1, 2, 3, 1], 4),
    ([2, 1, 1, 2], 3),              # a straight row would give 4 (first + last)
    ([5], 5),                       # one house: it has no neighbours
    ([0], 0),
    ([1, 2], 2),                    # two houses are neighbours on both sides
    ([2, 1], 2),
    ([1, 2, 3], 3),                 # three houses: all mutually adjacent, take the richest
    ([1, 1, 1], 1),
    ([1, 3, 1, 3, 100], 103),
    ([200, 3, 140, 20, 10], 340),   # row answer 350 would use first and last
    ([9, 1, 1, 9, 1, 1, 9], 19),    # row answer 27 uses both ends; best circle plan is 9 + 9 + 1
    ([1000] * 100, 50_000),         # largest input: 50 of 100 houses
    ([1000] * 99, 49_000),          # odd circle: only 49 of 99 houses fit
    (RANDOM_100, 31_992),           # 100 random houses: recursion without memo never finishes
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_house_robber_ii(nums, expected):
    got = mod.Solution().rob(fresh(nums))
    check(got, expected, nums=nums)
