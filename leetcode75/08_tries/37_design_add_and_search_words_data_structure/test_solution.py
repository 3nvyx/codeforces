import random

import pytest
from lckit import check_ops, load

mod = load(__file__)


def script(*steps):
    """("addWord", "bad", None), ("search", "b.d", True), ... -> (ops, args, expected)."""
    ops = ["WordDictionary"] + [name for name, _, _ in steps]
    args = [[]] + [[text] for _, text, _ in steps]
    expected = [None] + [result for _, text, result in steps]
    return ops, args, expected


def big_script():
    """5,000 addWord calls, then 5,000 searches: the limit of 10,000 calls.

    Every word has 25 letters and they all start with the same 15, so comparing a pattern
    against the stored words one by one costs 5,000 long comparisons per search, and most
    searches here are misses that have to look at every word.
    Expected answers are known by construction:
      - a stored word with one or two letters replaced by '.' matches;
      - no stored word contains 'z', so a pattern with a 'z' matches nothing;
      - every stored word has 25 letters, so a 24-letter pattern matches nothing.
    """
    rng = random.Random(211)
    letters = "abcdefghijklmnopqrstuvwxy"         # no 'z'
    start = "".join(rng.choice(letters) for _ in range(15))
    words = set()
    while len(words) < 5_000:
        words.add(start + "".join(rng.choice(letters) for _ in range(10)))
    words = sorted(words)
    rng.shuffle(words)

    steps = [("addWord", w, None) for w in words]
    for i in range(5_000):
        pattern = list(rng.choice(words))
        pattern[rng.randrange(15)] = "."          # one dot inside the shared start ...
        if i % 2 == 0:
            pattern[rng.randrange(17, 24)] = "."  # ... and sometimes a second one near the end
        kind = i % 10
        if kind == 0:
            steps.append(("search", "".join(pattern), True))
        elif kind == 1:
            steps.append(("search", "".join(pattern[:24]), False))
        else:
            pattern[24] = "z"
            steps.append(("search", "".join(pattern), False))
    return script(*steps)


CASES = [
    script(("addWord", "bad", None), ("addWord", "dad", None), ("addWord", "mad", None),
           ("search", "pad", False), ("search", "bad", True), ("search", ".ad", True),
           ("search", "b..", True)),
    # nothing added yet
    script(("search", "a", False), ("search", ".", False)),
    # '.' stands for exactly one letter: never zero, never two
    script(("addWord", "a", None), ("search", ".", True), ("search", "..", False),
           ("search", "a.", False), ("search", ".a", False), ("search", "a", True)),
    # a prefix of a stored word is not a word, with or without dots
    script(("addWord", "bad", None), ("search", "ba", False), ("search", "b.", False),
           ("search", "..", False), ("search", "bad.", False), ("search", "....", False),
           ("search", "...", True)),
    # dots in every position
    script(("addWord", "code", None), ("search", ".ode", True), ("search", "c.de", True),
           ("search", "co.e", True), ("search", "cod.", True), ("search", ".o.e", True),
           ("search", "c..e", True), ("search", "..de", True), ("search", ".odx", False),
           ("search", "x.de", False)),
    # the first branch tried for a '.' fails, a later one succeeds: keep trying the others
    script(("addWord", "ax", None), ("addWord", "by", None), ("addWord", "cz", None),
           ("search", ".z", True), ("search", ".y", True), ("search", ".x", True),
           ("search", ".w", False), ("search", "a.", True), ("search", "b.", True)),
    # the dot must match a letter that is really there at that depth
    script(("addWord", "at", None), ("addWord", "and", None), ("addWord", "an", None),
           ("addWord", "add", None), ("search", "a", False), ("search", ".at", False),
           ("addWord", "bat", None), ("search", ".at", True), ("search", "an.", True),
           ("search", "a.d.", False), ("search", "b.", False), ("search", "a.d", True),
           ("search", ".", False)),
    # adding the same word twice, and adding more words after searching
    script(("addWord", "hello", None), ("addWord", "hello", None), ("search", "hello", True),
           ("search", "hell", False), ("addWord", "hell", None), ("search", "hell", True),
           ("search", "h.ll", True), ("search", "h.ll.", True), ("search", "h.llo.", False)),
    # words of different lengths that agree letter by letter
    script(("addWord", "a", None), ("addWord", "ab", None), ("addWord", "abc", None),
           ("search", "..", True), ("search", "...", True), ("search", "....", False),
           ("search", "a.c", True), ("search", ".b", True), ("search", ".c", False)),
    # the longest allowed word (25 letters) with two dots
    script(("addWord", "abcdefghijklmnopqrstuvwxy", None),
           ("search", ".bcdefghijklmnopqrstuvwx.", True),
           ("search", "abcdefghijkl..opqrstuvwxy", True),
           ("search", "abcdefghijkl..opqrstuvwxz", False),
           ("search", "abcdefghijklmnopqrstuvwx", False)),
    big_script(),
]


@pytest.mark.parametrize("ops, args, expected", CASES)
def test_design_add_and_search_words_data_structure(ops, args, expected):
    check_ops(mod.WordDictionary, ops, args, expected)
