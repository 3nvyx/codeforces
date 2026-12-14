import random
from itertools import accumulate

import pytest
from lckit import check, fresh, load

mod = load(__file__)


def _peak_on_timeline(intervals):
    """Independent oracle: +1 at every start, -1 at every end on an array indexed by time,
    then the largest running total. A meeting that ends at t and one that starts at t cancel
    out in the same slot, so touching meetings share a room."""
    delta = [0] * (max(end for _, end in intervals) + 1)
    for start, end in intervals:
        delta[start] += 1
        delta[end] -= 1
    return max(accumulate(delta))


_rng = random.Random(67)
N = 50_000

# Back-to-back meetings, shuffled: one room is enough. Counting, for every meeting, how many
# others are running when it starts is 2.5 billion steps here.
LARGE_CHAIN = [[10 * i, 10 * i + 10] for i in range(N)]
_rng.shuffle(LARGE_CHAIN)

# [0, 100000], [1, 99999], ..., all running at time 50000: every meeting needs its own room.
# "Scan the list of rooms for a free one" is quadratic on this.
LARGE_NESTED = [[i, 2 * N - i] for i in range(N)]
_rng.shuffle(LARGE_NESTED)

# Random meetings of length 1..2000 over the whole time range (about 50 rooms).
LARGE_RANDOM = []
for _ in range(N):
    _start = _rng.randint(0, 998_000)
    LARGE_RANDOM.append([_start, _start + _rng.randint(1, 2000)])

CASES = [
    # (intervals, expected)
    ([[0, 30], [5, 10], [15, 20]], 2),
    ([[7, 10], [2, 4]], 1),
    ([[0, 5], [5, 10]], 1),                              # touching meetings share a room
    ([[1, 5], [2, 6], [3, 7], [4, 8]], 4),
    ([[5, 8]], 1),                                       # single meeting
    ([[1, 2], [1, 2], [1, 2]], 3),                       # identical meetings
    ([[1, 10], [2, 3], [4, 5], [6, 7]], 2),              # "count clashing pairs" says 3 or 4
    ([[2, 11], [6, 16], [11, 16]], 2),                   # a room frees up at 11 just in time
    ([[1, 4], [2, 5], [4, 6], [5, 7]], 2),               # handling a start before an end at the same time gives 3
    ([[0, 10], [10, 20], [20, 30], [5, 15], [15, 25]], 2),
    ([[1, 5], [8, 9], [8, 9]], 2),                       # the busiest moment comes late
    ([[0, 1_000_000], [0, 1], [999_999, 1_000_000]], 2), # extremes of the range
    (LARGE_CHAIN, 1),
    (LARGE_NESTED, N),
    (LARGE_RANDOM, _peak_on_timeline(LARGE_RANDOM)),
]


@pytest.mark.parametrize("intervals, expected", CASES)
def test_meeting_rooms_ii(intervals, expected):
    got = mod.Solution().minMeetingRooms(fresh(intervals))
    check(got, expected, intervals=intervals)
