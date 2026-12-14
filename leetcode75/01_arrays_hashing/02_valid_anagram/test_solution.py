import random

import pytest
from lckit import check, load

mod = load(__file__)

_rng = random.Random(242)
_letters = list("ab" * 25_000)
_rng.shuffle(_letters)
BIG = "".join(_letters)                       # 50,000 letters, half a, half b
BIG_SORTED = "a" * 25_000 + "b" * 25_000
BIG_OFF_BY_ONE = "a" * 24_999 + "b" * 25_001  # same length, one letter swapped

CASES = [
    # (s, t, expected)
    ("anagram", "nagaram", True),
    ("rat", "car", False),
    ("ab", "a", False),             # different lengths
    ("a", "a", True),
    ("a", "b", False),
    ("abc", "cba", True),
    ("aab", "abb", False),          # same set of letters, different counts
    ("aacc", "ccac", False),        # breaks "compare set(s) with set(t)"
    ("abcd", "abce", False),
    ("zzzz", "zzzz", True),
    (BIG, BIG_SORTED, True),
    (BIG, BIG_OFF_BY_ONE, False),
]


@pytest.mark.parametrize("s, t, expected", CASES)
def test_valid_anagram(s, t, expected):
    got = mod.Solution().isAnagram(s, t)
    check(got, expected, s=s, t=t)
