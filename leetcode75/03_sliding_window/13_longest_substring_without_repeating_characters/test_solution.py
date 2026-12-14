import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)


def _from_every_start(s):
    """Independent answer: from each start, extend until the first repeated character."""
    best = 0
    for i in range(len(s)):
        seen = set()
        j = i
        while j < len(s) and s[j] not in seen:
            seen.add(s[j])
            j += 1
        best = max(best, j - i)
    return best


_rng = random.Random(3)
N = 50_000

_PRINTABLE = "".join(chr(c) for c in range(32, 127))            # the 95 printable ASCII chars
_LETTERS = "abcdefghijklmnopqrstuvwxyz"

# All 95 characters in a fixed cycle: every window of 95 is repeat-free, no window of 96 is.
BIG_CYCLE = (_PRINTABLE * (N // 95 + 1))[:N]
BIG_SAME = "a" * N
# a..z then z..a, over and over: repeats sit right at the turning points, so the best is 26.
BIG_ZIGZAG = ((_LETTERS + _LETTERS[::-1]) * (N // 52 + 1))[:N]
# Random text over six letters; expected value from the slow method above.
MEDIUM_RANDOM = "".join(_rng.choice("abcdef") for _ in range(3_000))

CASES = [
    # (s, expected)
    ("abcabcbb", 3),
    ("bbbbb", 1),
    ("pwwkew", 3),
    ("", 0),
    (" ", 1),                      # a space is a character
    ("au", 2),
    ("aA", 2),                     # case matters
    ("dvdf", 3),                   # "vdf": clearing the whole window on a repeat gives 2
    ("abba", 2),                   # the old "a" is outside the window: left must not move back
    ("tmmzuxt", 5),                # "mzuxt": same trap, the first "t" is long gone
    ("a1!a1!b", 4),                # digits and symbols: "a1!b"
    (MEDIUM_RANDOM, _from_every_start(MEDIUM_RANDOM)),
    (BIG_CYCLE, 95),               # checking every substring is over a billion of them
    (BIG_SAME, 1),
    (BIG_ZIGZAG, 26),
]


def _id(value):
    """Keep the 50,000-character inputs out of the test id."""
    if isinstance(value, str) and len(value) > 40:
        return f"{len(value)}_chars"
    return None


@pytest.mark.parametrize("s, expected", CASES, ids=_id)
def test_longest_substring_without_repeating_characters(s, expected):
    got = mod.Solution().lengthOfLongestSubstring(fresh(s))
    check(got, expected, s=s)
