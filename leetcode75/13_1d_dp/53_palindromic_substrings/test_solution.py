import random

import pytest
from lckit import check, load

mod = load(__file__)

_rng = random.Random(53)
RANDOM_AB = "".join(_rng.choice("ab") for _ in range(1000))

ALPHABET = "abcdefghijklmnopqrstuvwxyz"

CASES = [
    # (s, expected)
    ("abc", 3),                 # only the single characters
    ("aaa", 6),                 # a, a, a, aa, aa, aaa: equal text at different positions counts again
    ("a", 1),
    ("aa", 3),
    ("ab", 2),
    ("aba", 4),
    ("abba", 6),                # even-length centres: "bb" and "abba"
    ("abab", 6),
    ("aaaa", 10),
    ("racecar", 10),
    ("fdsklf", 6),
    # Largest input: every one of the n(n+1)/2 substrings is a palindrome. Checking each one
    # character by character is O(n^3) and needs well over a second here; any O(n^2) method
    # needs a few hundredths. Hence the 1s limit on this case.
    pytest.param("a" * 1000, 500_500, marks=pytest.mark.time_limit(1)),
    ("ab" * 500, 250_500),      # exactly the odd-length substrings are palindromes
    ((ALPHABET * 39)[:1000], 1000),     # no repeats nearby: single characters only
    (RANDOM_AB, 2865),          # 1000 random a/b characters
]


@pytest.mark.parametrize("s, expected", CASES)
def test_palindromic_substrings(s, expected):
    got = mod.Solution().countSubstrings(s)
    check(got, expected, s=s)
