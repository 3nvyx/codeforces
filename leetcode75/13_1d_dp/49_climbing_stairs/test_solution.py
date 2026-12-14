import pytest
from lckit import check, load

mod = load(__file__)

CASES = [
    # (n, expected)
    (1, 1),
    (2, 2),
    (3, 3),
    (4, 5),
    (5, 8),
    (6, 13),
    (10, 89),
    (20, 10_946),
    (30, 1_346_269),
    (38, 63_245_986),           # plain recursion already needs ~10^8 calls here
    (44, 1_134_903_170),
    (45, 1_836_311_903),        # largest input: billions of calls without memoization
]


@pytest.mark.parametrize("n, expected", CASES)
def test_climbing_stairs(n, expected):
    got = mod.Solution().climbStairs(n)
    check(got, expected, n=n)
