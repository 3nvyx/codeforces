import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)


def _per_letter(s, k):
    """Independent answer: for each letter, the longest window with at most k OTHER letters."""
    best = 0
    for target in set(s):
        left = others = 0
        for right, ch in enumerate(s):
            if ch != target:
                others += 1
            while others > k:
                if s[left] != target:
                    others -= 1
                left += 1
            best = max(best, right - left + 1)
    return best


_rng = random.Random(424)
N = 100_000

# Large cases with answers known by construction. In all of them a valid window can be very
# long, so "try every start and extend" does billions of steps.
BIG_HALVES = "A" * (N // 2) + "B" * (N // 2)
BIG_ALTERNATING = "AB" * (N // 2)        # any window of length L holds L // 2 of the rarer letter
# Random text over four letters with a small budget; expected value from the method above.
MEDIUM_RANDOM = "".join(_rng.choice("ABCD") for _ in range(20_000))

CASES = [
    # (s, k, expected)
    ("ABAB", 2, 4),
    ("AABABBA", 1, 4),
    ("ABCDE", 0, 1),
    ("A", 0, 1),
    ("A", 1, 1),                           # nothing to replace; answer is capped by len(s)
    ("AAAA", 2, 4),                        # "most common count + k" would say 6
    ("ABCDE", 5, 5),                       # k == len(s)
    ("ABCDE", 1, 2),
    ("AAAB", 0, 3),                        # k = 0: just the longest existing run
    ("ABBB", 1, 4),                        # the letter to keep is not the window's first letter
    ("BAAAB", 2, 5),
    ("ABCABCABC", 2, 4),
    (MEDIUM_RANDOM, 50, _per_letter(MEDIUM_RANDOM, 50)),
    (BIG_HALVES, 1, N // 2 + 1),           # one whole half plus one replaced neighbour
    (BIG_ALTERNATING, N // 2 - 1, N - 1),  # one replacement short of converting everything
]


def _id(value):
    """Keep the 100,000-character inputs out of the test id."""
    if isinstance(value, str) and len(value) > 40:
        return f"{len(value)}_chars"
    return None


@pytest.mark.parametrize("s, k, expected", CASES, ids=_id)
def test_longest_repeating_character_replacement(s, k, expected):
    got = mod.Solution().characterReplacement(fresh(s), k)
    check(got, expected, s=s, k=k)
