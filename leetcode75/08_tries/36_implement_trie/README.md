# 36. Implement Trie (Prefix Tree)

**LeetCode 208** · Medium · Tries

## Problem

A **trie** (also called a prefix tree) stores a set of words so that you can quickly ask "is
this word stored?" and "does any stored word start with these letters?".

Implement a class `Trie`:

- `Trie()` creates an empty trie.
- `insert(word)` stores the string `word`. Returns nothing.
- `search(word)` returns `True` if exactly this string was inserted before, otherwise `False`.
- `startsWith(prefix)` returns `True` if at least one inserted word begins with `prefix`,
  otherwise `False`. A word counts as starting with itself.

Inserting the same word twice is allowed and changes nothing.

## Examples

```
trie = Trie()
trie.insert("apple")
trie.search("apple")      # True
trie.search("app")        # False: "app" itself was never inserted
trie.startsWith("app")    # True:  "apple" begins with "app"
trie.insert("app")
trie.search("app")        # True
```

The tests write the same thing as three lists, LeetCode style: the method names, the arguments
of each call, and the expected return values (`None` for calls that return nothing).

```
Operations: ["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
Arguments:  [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
Expected:   [None, None, True, False, True, None, True]
```

## Constraints

- `1 <= len(word), len(prefix) <= 2000`
- Words and prefixes contain only lowercase English letters `a`-`z`.
- At most `30_000` calls in total to `insert`, `search` and `startsWith`.
- The last test makes all 30,000 calls: 14,000 inserts followed by 16,000 queries. Scanning
  every stored word on each query is too slow for it.

## Your task

Fill in the four methods of `Trie` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 36
```

Stuck? Go in this order: `./lc hint 36` → `explanation.md` → `reference.py`.
