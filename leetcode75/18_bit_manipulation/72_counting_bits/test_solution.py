import pytest
from lckit import check, load

mod = load(__file__)


def _by_counting_digits(n):
    """Independent oracle: count the '1' characters of each number's binary string."""
    return [bin(i).count("1") for i in range(n + 1)]


CASES = [
    # (n, expected)
    (2, [0, 1, 1]),
    (5, [0, 1, 1, 2, 1, 2]),
    (0, [0]),                                   # smallest input: the list still has one entry
    (1, [0, 1]),
    (3, [0, 1, 1, 2]),
    (8, [0, 1, 1, 2, 1, 2, 2, 3, 1]),           # ends exactly on a power of two
    (15, [0, 1, 1, 2, 1, 2, 2, 3, 1, 2, 2, 3, 2, 3, 3, 4]),   # ends on all ones
    (16, _by_counting_digits(16)),
    (1023, _by_counting_digits(1023)),
    (1024, _by_counting_digits(1024)),
    (65_536, _by_counting_digits(65_536)),      # 2**16
    (100_000, _by_counting_digits(100_000)),    # upper limit
]


@pytest.mark.parametrize("n, expected", CASES)
def test_counting_bits(n, expected):
    got = mod.Solution().countBits(n)
    check(got, expected, n=n)
