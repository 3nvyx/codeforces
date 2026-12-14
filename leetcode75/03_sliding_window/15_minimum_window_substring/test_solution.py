import random
from collections import Counter

import pytest
from lckit import check, fail, fresh, load

mod = load(__file__)


def _brute(s, t):
    """A shortest covering window, the slow and obviously correct way (small inputs only)."""
    need = Counter(t)
    for size in range(len(t), len(s) + 1):
        for i in range(len(s) - size + 1):
            window = Counter(s[i:i + size])
            if all(window[c] >= need[c] for c in need):
                return s[i:i + size]
    return ""


_rng = random.Random(76)
N = 100_000

# Small random cases; the expected window comes from _brute.
RANDOM_S1 = "".join(_rng.choice("abc") for _ in range(60))
RANDOM_T1 = "".join(_rng.choice("abc") for _ in range(7))
RANDOM_S2 = "".join(_rng.choice("aAbB") for _ in range(60))
RANDOM_T2 = "ABba"

# Large cases, answers known by construction.
# 1. The only "b" is the last character, so every window must reach the end of s.
#    "From every start, scan forward until t is covered" is ~5 billion steps.
LATE_S = "a" * (N - 1) + "b"
# 2. t is 40,000 characters long and needs ALL the a's and b's of s, so the only window is
#    the whole middle block. Anything that re-examines t for each position of s is far too slow.
BLOCK_S = "c" * 30_000 + "a" * 20_000 + "b" * 20_000 + "c" * 30_000
_block_t = list("a" * 20_000 + "b" * 20_000)
_rng.shuffle(_block_t)
BLOCK_T = "".join(_block_t)
# 3. Two candidate windows: a...b (60,002 long) and then b...a (39,999 long). The first
#    window found is not the shortest.
TWO_S = "a" + "x" * 60_000 + "b" + "x" * 39_997 + "a"
# 4. No window exists: s has no "b" at all.
NONE_S = "a" * N
NONE_T = "a" * (N - 1) + "b"

CASES = [
    # (s, t, expected)  expected is one shortest window, or "" when there is none
    ("ADOBECODEBANC", "ABC", "BANC"),
    ("a", "a", "a"),
    ("a", "aa", ""),                           # duplicates in t must be matched
    ("abc", "abcd", ""),                       # t longer than s
    ("bba", "ab", "ba"),                       # surplus b at the front must be dropped
    ("aaflslflsldkalskaaa", "aaa", "aaa"),
    ("abc", "cba", "abc"),                     # order inside the window does not matter
    ("aA", "A", "A"),                          # case-sensitive
    ("cabwefgewcwaefgcf", "cae", "cwae"),      # best window is found late, in the middle
    (RANDOM_S1, RANDOM_T1, _brute(RANDOM_S1, RANDOM_T1)),
    (RANDOM_S2, RANDOM_T2, _brute(RANDOM_S2, RANDOM_T2)),
    (LATE_S, "ab", "ab"),
    (BLOCK_S, BLOCK_T, BLOCK_S[30_000:70_000]),
    (TWO_S, "ab", TWO_S[60_001:]),
    (NONE_S, NONE_T, ""),
]


def _id(value):
    """Keep the 100,000-character inputs out of the test id."""
    if isinstance(value, str) and len(value) > 40:
        return f"{len(value)}_chars"
    return None


def _brief(text):
    return repr(text) if len(text) <= 60 else f"{text[:30]!r}... ({len(text)} characters)"


@pytest.mark.parametrize("s, t, expected", CASES, ids=_id)
def test_minimum_window_substring(s, t, expected):
    got = mod.Solution().minWindow(fresh(s), fresh(t))
    if expected == "":
        check(got, "", s=s, t=t)
        return
    # Any window of the minimum length is accepted: it must be a real substring of s and
    # contain every character of t (with duplicates).
    ok = (
        isinstance(got, str)
        and len(got) == len(expected)
        and got in s
        and not (Counter(t) - Counter(got))
    )
    if not ok:
        fail(got, f"{_brief(expected)} (or another covering window of length {len(expected)})",
             s=s, t=t)
