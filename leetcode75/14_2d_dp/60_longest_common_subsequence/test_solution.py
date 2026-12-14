import random

import pytest
from lckit import check, load

mod = load(__file__)

_rng = random.Random(60)
RANDOM_A = "".join(_rng.choice("abcd") for _ in range(900))
RANDOM_B = "".join(_rng.choice("abcd") for _ in range(900))
LONG = "".join(_rng.choice("abc") for _ in range(1000))
SHORT = "".join(_rng.choice("abcd") for _ in range(60))      # the d's can never match

CASES = [
    # (text1, text2, expected)
    ("abcde", "ace", 3),
    ("abc", "abc", 3),
    ("abc", "def", 0),                      # nothing in common
    ("a", "a", 1),
    ("a", "b", 0),
    ("ab", "ba", 1),                        # same letters, different order: not 2
    ("abcdef", "acf", 3),                   # gaps are allowed: longest common SUBSTRING would be 1
    ("bl", "yby", 1),
    ("ezupkr", "ubmrapg", 2),
    ("abcba", "abcbcba", 5),                # the shorter string is entirely a subsequence
    ("aggtab", "gxtxayb", 4),               # "gtab"
    # Large inputs: 900 x 900 = 810,000 table cells. Recursion without memoization branches
    # in two at every mismatch and never finishes on these.
    ("a" * 900, "b" * 900, 0),
    ("ab" * 450, "ba" * 450, 899),
    (RANDOM_A, RANDOM_B, 576),
    (LONG, SHORT, 42),                      # 1000 vs 60 characters; SHORT has 42 non-d letters
]


@pytest.mark.parametrize("text1, text2, expected", CASES)
def test_longest_common_subsequence(text1, text2, expected):
    got = mod.Solution().longestCommonSubsequence(text1, text2)
    check(got, expected, text1=text1, text2=text2)
