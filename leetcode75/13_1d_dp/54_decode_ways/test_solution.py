import pytest
from lckit import check, load

mod = load(__file__)

CASES = [
    # (s, expected)
    ("12", 2),
    ("226", 3),
    ("06", 0),                  # leading zero
    ("10", 1),                  # the 0 must pair with the 1
    ("27", 1),                  # 27 > 26: only "2|7"
    ("0", 0),
    ("1", 1),
    ("100", 0),                 # the second 0 has nothing valid to pair with ("00")
    ("110", 1),                 # "1|10": the first 1 cannot take the middle 1 with it
    ("230", 0),                 # "30" is not a code
    ("2611055971756562", 4),
    ("1111111111", 89),         # ten 1s: Fibonacci growth
    # Long inputs. The number of calls made by recursion without memoization grows like the
    # answer itself, so these never finish that way. Answers stay below 2^31.
    ("1" * 45, 1_836_311_903),
    ("1" * 44 + "10" + "9" * 54, 1_134_903_170),    # length 100
    ("26" * 30, 1_073_741_824),                     # each "26" is 2 ways, "62" never pairs: 2^30
]


@pytest.mark.parametrize("s, expected", CASES)
def test_decode_ways(s, expected):
    got = mod.Solution().numDecodings(s)
    check(got, expected, s=s)
