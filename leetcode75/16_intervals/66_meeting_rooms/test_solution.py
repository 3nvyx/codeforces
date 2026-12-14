import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)

_rng = random.Random(66)

# 50,000 back-to-back meetings [0,10], [10,20], ..., shuffled. They only touch, so the answer
# is True, and a solution that compares every pair needs over a billion checks to find that out.
LARGE_FREE = [[10 * i, 10 * i + 10] for i in range(50_000)]
_rng.shuffle(LARGE_FREE)

# The same schedule plus one short meeting dropped into the middle of [250000, 250010].
LARGE_ONE_CLASH = LARGE_FREE[:]
LARGE_ONE_CLASH.insert(_rng.randrange(len(LARGE_ONE_CLASH)), [250_004, 250_006])

CASES = [
    # (intervals, expected)
    ([[0, 30], [5, 10], [15, 20]], False),
    ([[7, 10], [2, 4]], True),
    ([[0, 5], [5, 10]], True),                       # touching is not a clash
    ([[5, 10], [0, 5]], True),                       # touching, given in reverse order
    ([], True),                                      # no meetings
    ([[5, 8]], True),                                # single meeting
    ([[0, 5], [4, 10]], False),                      # overlap by one unit
    ([[1, 2], [1, 2]], False),                       # identical meetings
    ([[1, 10], [2, 3]], False),                      # one inside the other
    ([[9, 10], [1, 2], [5, 6], [3, 4]], True),       # unsorted, all separate
    ([[1, 5], [8, 9], [4, 6]], False),               # the clash is between non-neighbours in the input
    ([[13, 15], [1, 13]], True),
    ([[0, 1_000_000], [999_999, 1_000_000]], False), # extremes of the range
    (LARGE_FREE, True),
    (LARGE_ONE_CLASH, False),
]


@pytest.mark.parametrize("intervals, expected", CASES)
def test_meeting_rooms(intervals, expected):
    got = mod.Solution().canAttendMeetings(fresh(intervals))
    check(got, expected, intervals=intervals)
