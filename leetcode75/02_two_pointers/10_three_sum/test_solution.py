import random
from itertools import combinations

import pytest
from lckit import check_unordered, fresh, load

mod = load(__file__)


def _brute(nums):
    """Every distinct zero-sum triplet, the slow and obviously correct way (small inputs only)."""
    found = {tuple(sorted(c)) for c in combinations(nums, 3) if sum(c) == 0}
    return [list(t) for t in found]


_rng = random.Random(15)

# 60 values from a narrow range: lots of repeated values and lots of triplets.
MEDIUM = [_rng.randint(-10, 10) for _ in range(60)]

# Large case at the size limit with an answer known by construction: 2,999 distinct ODD
# numbers and a single 0. Three odd numbers never sum to 0 (the sum is odd), and with only one
# 0 available the only zero-sum triplets are [-x, 0, x] for the x that occur with both signs.
# Sort + two pointers still does its full O(n^2) scan here; the O(n^3) triple loop needs
# billions of iterations.
_pool = _rng.sample(range(1, 100_000, 2), 2100)           # 2,100 distinct positive odd numbers
_positives = _pool[:1500]
_negatives = [-x for x in _pool[:900]] + [-x for x in _pool[1501:]]   # 900 have a partner
LARGE = _positives + _negatives + [0]
_rng.shuffle(LARGE)
LARGE_EXPECTED = [[-x, 0, x] for x in _pool[:900]]

CASES = [
    # (nums, expected)
    ([-1, 0, 1, 2, -1, -4], [[-1, -1, 2], [-1, 0, 1]]),
    ([0, 1, 1], []),
    ([0, 0, 0], [[0, 0, 0]]),
    ([0, 0, 0, 0], [[0, 0, 0]]),                    # same triplet must not be listed twice
    ([1, 2, -3], [[-3, 1, 2]]),                     # smallest input, not sorted
    ([1, 2, 3], []),                                # all positive
    ([-5, -4, -3, -2, -1], []),                     # all negative
    ([-2, 0, 0, 2, 2], [[-2, 0, 2]]),               # repeats on both sides of a hit
    ([-2, -2, 4, 1, 1, 0], [[-2, -2, 4], [-2, 1, 1]]),   # a value used twice in one triplet
    ([3, -2, 1, 0, -1, 2, -3],
     [[-3, 0, 3], [-3, 1, 2], [-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]),
    ([100_000, -100_000, 0, 50_000, 50_000, -50_000, -50_000],
     [[-100_000, 0, 100_000], [-100_000, 50_000, 50_000],
      [-50_000, -50_000, 100_000], [-50_000, 0, 50_000]]),   # extremes of the value range
    (MEDIUM, _brute(MEDIUM)),
    ([0] * 3000, [[0, 0, 0]]),                      # 3,000 zeros, one triplet
    (LARGE, LARGE_EXPECTED),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_three_sum(nums, expected):
    got = mod.Solution().threeSum(fresh(nums))
    # Any order of triplets and any order inside a triplet is accepted; a triplet listed
    # twice is not.
    check_unordered(got, expected, inner=True, nums=nums)
