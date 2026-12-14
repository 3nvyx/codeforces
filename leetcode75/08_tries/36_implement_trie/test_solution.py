import random

import pytest
from lckit import check_ops, load

mod = load(__file__)


def script(*steps):
    """("insert", "apple", None), ("search", "apple", True), ... -> (ops, args, expected)."""
    ops = ["Trie"] + [name for name, _, _ in steps]
    args = [[]] + [[text] for _, text, _ in steps]
    expected = [None] + [result for _, _, result in steps]
    return ops, args, expected


def big_script():
    """14,000 inserts, then 16,000 queries: the limit of 30,000 calls.

    13,000 of the queries are startsWith misses. A Trie that keeps a plain list or set of
    words has to scan all 14,000 of them for each miss, which is far too slow.
    Expected answers come from two Python sets (all words, all prefixes of words).
    """
    rng = random.Random(208)
    letters = "abcdefghijklmnopqrstuvwxy"         # no 'z', so a text containing 'z' is a sure miss
    words = set()
    while len(words) < 14_000:
        words.add("".join(rng.choice(letters) for _ in range(rng.randint(6, 12))))
    words = sorted(words)
    rng.shuffle(words)
    prefixes = {w[:i] for w in words for i in range(1, len(w) + 1)}
    word_set = set(words)

    queries = []
    for _ in range(13_000):
        w = rng.choice(words)
        queries.append(("startsWith", w[:-1] + "z", False))        # wrong only in the last letter
    for _ in range(3_000):
        w = rng.choice(words)
        text = rng.choice((w, w[: rng.randint(1, len(w) - 1)], w + "z", w[:-1] + "z"))
        if rng.random() < 0.6:
            queries.append(("search", text, text in word_set))
        else:
            queries.append(("startsWith", text, text in prefixes))
    rng.shuffle(queries)
    return script(*[("insert", w, None) for w in words], *queries)


LONG = "ab" * 1000                                # the longest allowed word: 2,000 letters

CASES = [
    script(("insert", "apple", None), ("search", "apple", True), ("search", "app", False),
           ("startsWith", "app", True), ("insert", "app", None), ("search", "app", True)),
    # nothing inserted yet
    script(("search", "a", False), ("startsWith", "a", False)),
    # a whole word is also a prefix of itself; a longer text is neither
    script(("insert", "cat", None), ("startsWith", "cat", True), ("search", "cats", False),
           ("startsWith", "cats", False), ("search", "ca", False), ("startsWith", "c", True)),
    # short word first, longer word second: the short one must stay a word
    script(("insert", "in", None), ("insert", "inn", None), ("insert", "inner", None),
           ("search", "in", True), ("search", "inn", True), ("search", "inne", False),
           ("search", "inner", True), ("startsWith", "inne", True)),
    # long word first, then its prefix
    script(("insert", "banana", None), ("search", "ban", False), ("insert", "ban", None),
           ("search", "ban", True), ("search", "banana", True), ("search", "bana", False)),
    # inserting twice changes nothing
    script(("insert", "dog", None), ("insert", "dog", None), ("search", "dog", True),
           ("startsWith", "do", True), ("search", "do", False)),
    # words that share nothing, single letters
    script(("insert", "a", None), ("insert", "z", None), ("search", "a", True),
           ("search", "z", True), ("search", "b", False), ("startsWith", "z", True),
           ("startsWith", "az", False), ("search", "za", False)),
    # same letters in another order are a different word; a suffix is not a prefix
    script(("insert", "listen", None), ("search", "silent", False), ("startsWith", "ten", False),
           ("startsWith", "isten", False), ("startsWith", "listen", True)),
    # branching after a common start
    script(("insert", "car", None), ("insert", "card", None), ("insert", "care", None),
           ("insert", "cat", None), ("search", "ca", False), ("startsWith", "ca", True),
           ("search", "card", True), ("search", "cart", False), ("startsWith", "cart", False),
           ("search", "cat", True)),
    # the longest allowed word
    script(("insert", LONG, None), ("search", LONG, True), ("search", LONG[:-1], False),
           ("startsWith", LONG[:-1], True), ("startsWith", LONG[:-1] + "a", False)),
    big_script(),
]


@pytest.mark.parametrize("ops, args, expected", CASES)
def test_implement_trie(ops, args, expected):
    check_ops(mod.Trie, ops, args, expected)
