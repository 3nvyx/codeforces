import random
import string

import pytest
from lckit import check_unordered, fresh, load

mod = load(__file__)


def _large():
    """10,000 words forming 5,000 anagram pairs, each pair with a unique letter signature."""
    rng = random.Random(49)
    signatures, words = set(), []
    while len(signatures) < 5_000:
        word = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(6, 12)))
        signature = "".join(sorted(word))
        if signature in signatures:
            continue
        signatures.add(signature)
        letters = list(word)
        rng.shuffle(letters)
        words += [word, "".join(letters)]
    rng.shuffle(words)
    groups = {}
    for word in words:
        groups.setdefault("".join(sorted(word)), []).append(word)
    return words, list(groups.values())


BIG_WORDS, BIG_GROUPS = _large()

CASES = [
    # (strs, expected groups; any order of groups and inside groups)
    (["eat", "tea", "tan", "ate", "nat", "bat"], [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]),
    ([""], [[""]]),
    (["a"], [["a"]]),
    (["abc", "def", "ghi"], [["abc"], ["def"], ["ghi"]]),            # no anagrams at all
    (["ab", "ba", "ab"], [["ab", "ba", "ab"]]),                      # repeated string kept twice
    (["aab", "abb", "aba"], [["aab", "aba"], ["abb"]]),              # same letters, other counts
    (["", "", "a"], [["", ""], ["a"]]),
    (["listen", "silent", "enlist", "google", "gogole"],
     [["listen", "silent", "enlist"], ["google", "gogole"]]),
    (["bdddddddddd", "bbbbbbbbbbc"], [["bdddddddddd"], ["bbbbbbbbbbc"]]),  # breaks counts joined without a separator
    (BIG_WORDS, BIG_GROUPS),
]


@pytest.mark.parametrize("strs, expected", CASES)
def test_group_anagrams(strs, expected):
    got = mod.Solution().groupAnagrams(fresh(strs))
    check_unordered(got, expected, inner=True, strs=strs)
