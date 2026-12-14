import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)

_rng = random.Random(50)
RANDOM_100 = [_rng.randint(0, 400) for _ in range(100)]

CASES = [
    # (nums, expected)
    ([1, 2, 3, 1], 4),
    ([2, 7, 9, 3, 1], 12),
    ([2, 1, 1, 2], 4),              # skip two in a row: beats "all even" (3) and "all odd" (3)
    ([5], 5),                       # one house
    ([0], 0),
    ([2, 1], 2),                    # two houses: take the richer one
    ([1, 2], 2),
    ([1, 3, 1], 3),                 # the middle house alone beats both ends together
    ([0, 0, 0], 0),
    ([4, 1, 2, 7, 5, 3, 1], 14),    # 4 + 7 + 3
    ([6, 6, 4, 8, 4, 3, 3, 10], 27),
    ([400] * 100, 20_000),          # largest input, all equal: 50 houses
    ([400, 0] * 50, 20_000),        # every even position
    ([0, 400, 0] * 33 + [0], 13_200),   # 33 rich houses at positions 1, 4, 7, ...: mixed parity
    (RANDOM_100, 11_464),           # 100 random houses: recursion without memo never finishes
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_house_robber(nums, expected):
    got = mod.Solution().rob(fresh(nums))
    check(got, expected, nums=nums)
