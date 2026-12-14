import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)

# 20,000 values: mostly 1 and -1, a handful of zeros, and thirty values of +-2.
# With at most thirty 2s no product can exceed 2^30.
_rng = random.Random(56)
RANDOM_BIG = [0 if _rng.random() < 0.0005 else _rng.choice((1, -1)) for _ in range(20_000)]
for _pos in _rng.sample(range(20_000), 30):
    RANDOM_BIG[_pos] = _rng.choice((2, -2))

TIGHT = pytest.mark.time_limit(1)

CASES = [
    # (nums, expected)
    ([2, 3, -2, 4], 6),
    ([-2, 0, -1], 0),               # the zero itself is the best subarray
    ([-2], -2),                     # single negative: the answer is negative
    ([0], 0),
    ([-2, 3, -4], 24),              # two negatives cancel: tracking only the max gives 3
    ([2, -5, -2, -4, 3], 24),       # three negatives: drop the first one, keep -2 * -4 * 3
    ([-1, -2, -3], 6),
    ([3, -1, 4], 4),                # one negative in the middle splits the array
    ([0, 2], 2),                    # restart after a zero
    ([-3, 0, 1, -2], 1),
    ([-2, -3, 0, -2, -40], 80),     # best product is after the zero
    ([1, 2, 3, 4], 24),
    # Large inputs. One pass needs a few milliseconds; trying all O(n^2) subarrays needs
    # seconds. These three cases get a 1-second limit so the difference is unmistakable.
    pytest.param([-1] * 20_000, 1, marks=TIGHT),
    pytest.param([1, -1] * 5000 + [0] + [2] * 30 + [0] + [-1] * 9000, 2**30, marks=TIGHT),
    pytest.param(RANDOM_BIG, 256, marks=TIGHT),         # random signs, 14 zeros
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_maximum_product_subarray(nums, expected):
    got = mod.Solution().maxProduct(fresh(nums))
    check(got, expected, nums=nums)
