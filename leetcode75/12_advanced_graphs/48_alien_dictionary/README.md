# 48. Alien Dictionary

**LeetCode 269** · Hard · Advanced Graphs

*(A subscriber-only problem on LeetCode. Everything you need is on this page.)*

## Problem

An alien language uses the lowercase letters `a`–`z`, but its alphabet is in a different,
unknown order. You are given `words`, a list of words that is claimed to be **sorted the way a
dictionary of that language would sort them**.

Dictionary (lexicographic) order under an alphabet works like this. To compare two words, find
the first position where their letters differ; the word whose letter comes earlier in the
alphabet comes first. If one word runs out before any difference appears (it is a prefix of the
other), the **shorter** word comes first. Equal words may be neighbours.

Work out an order of the letters that is consistent with the list and return it as a string.

- The string must contain **every distinct letter that appears in `words`, exactly once each**,
  and no other characters. Letters the list tells you nothing about can go anywhere.
- If several orders are consistent, return **any** of them. The tests accept every valid answer.
- If no order can make the list sorted, return the empty string `""`. That happens in two ways:
  the letter rules contradict each other, or a longer word is listed before its own prefix (for
  example `["abc", "ab"]`), which no alphabet can justify.

## Examples

```
Input:  words = ["wrt", "wrf", "er", "ett", "rftt"]
Output: "wertf"

# "wrt" before "wrf"  -> t comes before f
# "wrf" before "er"   -> w comes before e
# "er"  before "ett"  -> r comes before t
# "ett" before "rftt" -> e comes before r
# Together: w < e < r < t < f. Here that is the only valid answer.
```

```
Input:  words = ["z", "x"]
Output: "zx"
```

```
Input:  words = ["z", "x", "z"]
Output: ""            # z before x and x before z cannot both hold
```

```
Input:  words = ["abc", "ab"]
Output: ""            # "ab" is a prefix of "abc" and would have to come first
```

```
Input:  words = ["ab", "adc"]
Output: "abdc"        # the only rule is b before d; "acbd", "cabd", "bdac", ... are all accepted
```

## Constraints

- `1 <= len(words) <= 100`
- `1 <= len(words[i]) <= 100`
- every word consists of lowercase English letters only

## Your task

Fill in `Solution.alienOrder` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 48
```

Stuck? Go in this order: `./lc hint 48` → `explanation.md` → `reference.py`.
