import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)

A_WORDS = ["a" * k for k in range(1, 21)]           # "a", "aa", ..., twenty a's

# 1000 distinct random words of 5-20 letters over a-f, and a 300-letter sentence built from 24
# of them. The second version changes the last letter to one no word contains.
_rng = random.Random(57)
_words = set()
while len(_words) < 1000:
    _words.add("".join(_rng.choice("abcdef") for _ in range(_rng.randint(5, 20))))
BIG_DICT = sorted(_words)
_sentence = ""
while len(_sentence) < 300:
    _sentence += _rng.choice(BIG_DICT)
    if len(_sentence) > 300:                        # overshot: start again
        _sentence = ""
BIG_SENTENCE = _sentence

CASES = [
    # (s, wordDict, expected)
    ("leetcode", ["leet", "code"], True),
    ("applepenapple", ["apple", "pen"], True),          # a word used twice
    ("catsandog", ["cats", "dog", "sand", "and", "cat"], False),
    ("cars", ["car", "ca", "rs"], True),                # longest-match-first greedy fails
    ("abcd", ["ab", "abc", "d"], True),                 # shortest-match-first greedy fails
    ("a", ["a"], True),
    ("a", ["b"], False),
    ("ab", ["a"], False),                               # a covered prefix is not enough
    ("aaaaaaa", ["aaaa", "aaa"], True),                 # 7 = 4 + 3
    ("aaaaaaa", ["aaaa", "aa"], False),                 # 7 is odd, both words are even
    ("goalspecial", ["go", "goal", "goals", "special"], True),
    ("bb", ["a", "b", "bbb", "bbbb"], True),            # dictionary words longer than s
    # Every prefix splits in a huge number of ways, and the final "b" ruins all of them.
    # Backtracking without memoization tries them one by one and never finishes.
    ("a" * 299 + "b", A_WORDS, False),
    ("a" * 300, ["a" * 7, "a" * 11], True),             # 300 = 35 * 7 + 5 * 11
    (BIG_SENTENCE, BIG_DICT, True),                     # 1000-word dictionary
    (BIG_SENTENCE[:-1] + "z", BIG_DICT, False),
]


@pytest.mark.parametrize("s, wordDict, expected", CASES)
def test_word_break(s, wordDict, expected):
    got = mod.Solution().wordBreak(s, fresh(wordDict))
    check(got, expected, s=s, wordDict=wordDict)
