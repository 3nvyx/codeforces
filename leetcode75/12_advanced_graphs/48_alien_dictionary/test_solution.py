import random

import pytest
from lckit import check, fail, fresh, load

mod = load(__file__)


def problem_with(order, words):
    """None if `order` is a valid alphabet for `words`, otherwise what is wrong with it."""
    letters = {ch for word in words for ch in word}
    if not isinstance(order, str):
        return "the result must be a string"
    if len(order) != len(set(order)):
        return "a letter appears more than once"
    if set(order) != letters:
        missing = "".join(sorted(letters - set(order)))
        extra = "".join(sorted(set(order) - letters))
        return f"wrong set of letters (missing: '{missing}', not in any word: '{extra}')"
    rank = {ch: i for i, ch in enumerate(order)}
    for first, second in zip(words, words[1:]):
        if [rank[ch] for ch in first] > [rank[ch] for ch in second]:
            return f"'{first}' would sort after '{second}' under this order"
    return None


def sorted_alien_words(seed, alphabet_size, count, max_len):
    """`count` random words, sorted under a hidden random alphabet."""
    rng = random.Random(seed)
    alphabet = rng.sample("abcdefghijklmnopqrstuvwxyz", alphabet_size)
    rank = {ch: i for i, ch in enumerate(alphabet)}
    words = {
        "".join(rng.choice(alphabet) for _ in range(rng.randint(1, max_len)))
        for _ in range(count * 2)
    }
    words = sorted(words, key=lambda w: [rank[ch] for ch in w])[:count]
    used = {ch for word in words for ch in word}
    return words, "".join(ch for ch in alphabet if ch in used)


BIG_WORDS, BIG_ALPHABET = sorted_alien_words(seed=48, alphabet_size=26, count=100, max_len=100)
SHORT_WORDS, SHORT_ALPHABET = sorted_alien_words(seed=269, alphabet_size=8, count=100, max_len=4)

CASES = [
    # (words, one valid answer or "" when no order exists)
    (["wrt", "wrf", "er", "ett", "rftt"], "wertf"),
    (["z", "x"], "zx"),
    (["z", "x", "z"], ""),                          # contradiction: z < x and x < z
    (["abc", "ab"], ""),                            # longer word before its own prefix
    (["ab", "adc"], "abdc"),                        # one rule only; many valid answers
    (["z"], "z"),
    (["abc"], "abc"),               # no rules at all: all three letters must still be returned
    (["ab", "abc"], "abc"),                         # prefix first is legal and gives no rule
    (["ab", "ba"], "ab"),           # only the FIRST difference counts (b vs a later means nothing)
    (["ac", "ad", "bc", "bd"], "abcd"),             # rule c < d appears twice: count it once
    (["xa", "xb", "xc", "xa"], ""),     # cycle a < b < c < a; x is outside it, still no answer
    (["baa", "abcd", "abca", "cab", "cad"], "bdac"),
    (BIG_WORDS, BIG_ALPHABET),                      # 100 words up to 100 letters, all 26 letters
    (SHORT_WORDS, SHORT_ALPHABET),                  # 100 short words, many duplicate rules
    (BIG_WORDS[:99] + [BIG_WORDS[0]], ""),          # sorted list + its first word again: a cycle
]


@pytest.mark.parametrize("words, example", CASES)
def test_alien_dictionary(words, example):
    got = mod.Solution().alienOrder(fresh(words))
    if example == "":
        check(got, "", words=words)
        return
    problem = problem_with(got, words)
    if problem is not None:
        fail(got, f"any valid letter order, e.g. '{example}'  ({problem})", words=words)
