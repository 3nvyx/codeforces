import pytest
from lckit import check, load

mod = load(__file__)

CASES = [
    # (n, expected)
    (43261596, 964176192),            # 0x02941E9C -> 0x39782940
    (1, 2147483648),                  # lowest bit becomes the top bit (stopping when n == 0 returns 1)
    (4294967293, 3221225471),         # 0xFFFFFFFD -> 0xBFFFFFFF
    (0, 0),
    (2, 1073741824),                  # bit 1 -> bit 30
    (6, 1610612736),                  # 0x00000006 -> 0x60000000
    (2147483648, 1),                  # top bit becomes the lowest bit
    (2147483647, 4294967294),         # 0x7FFFFFFF -> 0xFFFFFFFE
    (2147483644, 1073741822),         # 0x7FFFFFFC -> 0x3FFFFFFE
    (4294967295, 4294967295),         # all ones stays all ones
    (65535, 4294901760),              # low half -> high half
    (305419896, 510274632),           # 0x12345678 -> 0x1E6A2C48
    (2863311530, 1431655765),         # 1010...10 -> 0101...01
    (2147483649, 2147483649),         # 0x80000001 reads the same both ways
    (15732480, 15732480),             # 0x00F00F00 reads the same both ways
]


@pytest.mark.parametrize("n, expected", CASES)
def test_reverse_bits(n, expected):
    got = mod.Solution().reverseBits(n)
    check(got, expected, n=n)
