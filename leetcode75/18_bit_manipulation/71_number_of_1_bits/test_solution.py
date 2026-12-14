import pytest
from lckit import check, load

mod = load(__file__)

CASES = [
    # (n, expected)
    (11, 3),                  # 1011
    (128, 1),                 # a single high-ish bit
    (2147483645, 30),
    (0, 0),                   # no bits set
    (1, 1),
    (255, 8),                 # 11111111
    (1023, 10),
    (12345, 6),               # 11000000111001
    (2**31 - 1, 31),          # largest signed 32-bit value
    (2**31, 1),               # only the top bit: a loop over 31 bits misses it
    (0x80000001, 2),          # top and bottom bit
    (0xAAAAAAAA, 16),         # 1010...10
    (0x55555555, 16),         # 0101...01
    (0xFFFFFFFF, 32),         # all 32 bits
]


@pytest.mark.parametrize("n, expected", CASES)
def test_number_of_1_bits(n, expected):
    got = mod.Solution().hammingWeight(n)
    check(got, expected, n=n)
