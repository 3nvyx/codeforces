import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)

_rng = random.Random(128)

ONE_RUN = list(range(100_000))                           # a single run, shuffled
_rng.shuffle(ONE_RUN)

# The same run start repeated 50,000 times. Counting upwards once per *list element*
# (instead of once per distinct value) redoes the whole run each time.
REPEATED_START = [0] * 50_000 + list(range(50_000))

# Runs of length 1, 2, ..., 400 separated by gaps, shuffled.
STAIRS, _base = [], 0
for _length in range(1, 401):
    STAIRS += range(_base, _base + _length)
    _base += _length + 5
_rng.shuffle(STAIRS)

CASES = [
    # (nums, expected)
    ([100, 4, 200, 1, 3, 2], 4),
    ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),
    ([], 0),
    ([5], 1),
    ([1, 2, 0, 1], 3),                              # duplicates count once
    ([7, 7, 7], 1),
    ([10, 20, 30], 1),                              # no two values are consecutive
    ([-1, -2, 0, 1], 4),                            # run crossing zero
    ([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6], 7),       # 3..9 beats -1..1
    ([1, 3, 5, 2, 4], 5),                           # pieces that join into one run
    ([10**9, 10**9 - 1, -(10**9)], 2),              # extreme values
    (ONE_RUN, 100_000),
    (REPEATED_START, 50_000),
    (STAIRS, 400),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_longest_consecutive_sequence(nums, expected):
    got = mod.Solution().longestConsecutive(fresh(nums))
    check(got, expected, nums=nums)
