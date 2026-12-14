import random

import pytest
from lckit import check, fail, fresh, load

mod = load(__file__)

_rng = random.Random(74)
N = 100_000

# 0..N-1 in order, so N is missing. `for i in range(n + 1): if i not in nums` scans half the
# list on average for every i: about 5 billion comparisons.
LARGE_MISSING_LAST = list(range(N))

# 1..N shuffled, so 0 is missing.
LARGE_MISSING_ZERO = list(range(1, N + 1))
_rng.shuffle(LARGE_MISSING_ZERO)

# 0..N shuffled with one value from the middle taken out.
_GONE = 61_803
LARGE_MISSING_MIDDLE = [x for x in range(N + 1) if x != _GONE]
_rng.shuffle(LARGE_MISSING_MIDDLE)

CASES = [
    # (nums, expected)
    ([3, 0, 1], 2),
    ([0, 1], 2),                             # the missing number is n itself
    ([9, 6, 4, 2, 3, 5, 7, 0, 1], 8),
    ([1], 0),                                # smallest input, 0 missing
    ([0], 1),                                # smallest input, n missing
    ([1, 2], 0),                             # 0 missing: "return the first gap after sorting" must handle the front
    ([0, 2], 1),
    ([2, 0, 3, 1], 4),
    ([4, 2, 1, 0], 3),
    ([5, 3, 0, 1, 2], 4),
    (LARGE_MISSING_LAST, N),
    (LARGE_MISSING_ZERO, 0),
    (LARGE_MISSING_MIDDLE, _GONE),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_missing_number(nums, expected):
    got = mod.Solution().missingNumber(fresh(nums))
    if isinstance(got, float):       # n * (n + 1) / 2 - sum(nums) gives 2.0 where the answer is 2
        fail(got, f"{expected} (an int, not a float: use // instead of /)", nums=nums)
    check(got, expected, nums=nums)
