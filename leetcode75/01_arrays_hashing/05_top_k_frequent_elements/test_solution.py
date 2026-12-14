import random

import pytest
from lckit import check_unordered, fresh, load

mod = load(__file__)

_rng = random.Random(347)

# About 50,000 distinct values that appear once, plus ten "heavy" values with
# frequencies 2..11. Calling nums.count(v) for every distinct value is O(n^2) here.
HEAVY = list(range(60_001, 60_011))
BIG = list(range(1, 49_991))
for _i, _v in enumerate(HEAVY):
    BIG += [_v] * (_i + 2)
_rng.shuffle(BIG)

# Value v appears v times (v = 1..446): about 100,000 numbers, few distinct values.
DENSE = [v for v in range(1, 447) for _ in range(v)]
_rng.shuffle(DENSE)

CASES = [
    # (nums, k, expected in any order)
    ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
    ([7], 1, [7]),
    ([4, 4, 5, 6], 1, [4]),
    ([4, 4, 5, 6, 6, 6], 2, [6, 4]),
    ([-1, -1, 2, 2, 2, 3], 2, [2, -1]),                 # negative values
    ([5, 5, 5, 5], 1, [5]),                             # one distinct value
    ([1, 2, 2, 3, 3, 3], 3, [1, 2, 3]),                 # k == number of distinct values
    ([3, 0, 1, 0], 1, [0]),                             # zero is a legitimate value
    ([9, 8, 9, 8, 9, 7, 7, 7, 7], 2, [7, 9]),           # most frequent value appears last
    (BIG, 10, HEAVY),
    (DENSE, 5, [442, 443, 444, 445, 446]),
]


@pytest.mark.parametrize("nums, k, expected", CASES)
def test_top_k_frequent_elements(nums, k, expected):
    got = mod.Solution().topKFrequent(fresh(nums), k)
    check_unordered(got, expected, nums=nums, k=k)
