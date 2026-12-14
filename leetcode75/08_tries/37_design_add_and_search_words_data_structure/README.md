# 37. Design Add and Search Words Data Structure

**LeetCode 211** · Medium · Tries

## Problem

Implement a class `WordDictionary` that stores words and can look them up with a wildcard:

- `WordDictionary()` creates an empty dictionary.
- `addWord(word)` stores `word`, which consists of lowercase letters. Returns nothing.
- `search(word)` returns `True` if some stored word matches `word`, otherwise `False`. Here
  `word` may contain dots: each `.` stands for **exactly one** letter, and it can be any letter.

"Matches" means the stored word has the same length as the pattern and agrees with it in every
position that is not a dot. A pattern without dots is a plain exact lookup.

## Examples

```
wd = WordDictionary()
wd.addWord("bad")
wd.addWord("dad")
wd.addWord("mad")
wd.search("pad")     # False: no such word
wd.search("bad")     # True
wd.search(".ad")     # True:  matches "bad", "dad" and "mad"
wd.search("b..")     # True:  matches "bad"
wd.search("b.")      # False: every stored word has three letters
wd.search("....")    # False: a dot never stands for "no letter"
```

The tests write this as three lists, LeetCode style:

```
Operations: ["WordDictionary", "addWord", "addWord", "addWord", "search", "search", "search", "search"]
Arguments:  [[], ["bad"], ["dad"], ["mad"], ["pad"], ["bad"], [".ad"], ["b.."]]
Expected:   [None, None, None, None, False, True, True, True]
```

## Constraints

- `1 <= len(word) <= 25`
- `addWord` receives lowercase English letters only.
- `search` receives lowercase English letters and `.`, with at most 2 dots per call.
- At most `10_000` calls in total to `addWord` and `search`.
- The last test makes all 10,000 calls: 5,000 words of 25 letters that all begin with the same
  15 letters, then 5,000 searches. Comparing the pattern with every stored word is too slow.

## Your task

Fill in the three methods of `WordDictionary` in `solution.py`, then press **Cmd+Shift+B** or
run:

```bash
./lc test 37
```

Stuck? Go in this order: `./lc hint 37` → `explanation.md` → `reference.py`.
