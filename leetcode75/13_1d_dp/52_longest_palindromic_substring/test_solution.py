import random

import pytest
from lckit import fail, load

mod = load(__file__)

_rng = random.Random(52)
RANDOM_AB = "".join(_rng.choice("ab") for _ in range(1000))

# A 200-character even-length palindrome buried in the middle of non-palindromic text.
MIRROR = "xy" * 50 + "yx" * 50
BURIED = "abcd" * 100 + MIRROR + "efgh" * 100

TIGHT = pytest.mark.time_limit(1)

CASES = [
    # (s, one longest palindromic substring) - any substring of the same length is accepted
    ("babad", "bab"),                   # "aba" is just as good
    ("cbbd", "bb"),                     # even length: the centre is between two characters
    ("a", "a"),
    ("ac", "a"),                        # no pair matches: any single character
    ("aa", "aa"),
    ("aaaa", "aaaa"),
    ("racecar", "racecar"),             # the whole string
    ("abacdfgdcaba", "aba"),            # reversing s and looking for a common substring finds "abacd"
    ("forgeeksskeegfor", "geeksskeeg"),
    ("Aa1221b", "1221"),                # digits are allowed; "A" and "a" are different characters
    # Largest input. Checking every substring character by character is O(n^3) and needs
    # well over a second here; any O(n^2) method needs a few hundredths. Hence the 1s limit.
    pytest.param("a" * 1000, "a" * 1000, marks=TIGHT),
    pytest.param("a" * 500 + "bc" + "a" * 498, "a" * 500, marks=TIGHT),    # long near-misses
    (("abc" * 334)[:1000], "a"),        # 1000 characters, nothing longer than 1
    (BURIED, MIRROR),
    (RANDOM_AB, "bbbabbaaabbbbbbaaabbabbb"),      # 1000 random a/b characters
]


@pytest.mark.parametrize("s, example", CASES)
def test_longest_palindromic_substring(s, example):
    got = mod.Solution().longestPalindrome(s)
    ok = (
        isinstance(got, str)
        and len(got) == len(example)
        and got == got[::-1]
        and got in s
    )
    if not ok:
        fail(got, f"any palindromic substring of length {len(example)}, e.g. {example!r:.60}", s=s)
