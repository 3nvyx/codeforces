# 38. Word Search II

**LeetCode 212** · Hard · Tries

## Problem

You are given `board`, a grid of lowercase letters with `m` rows and `n` columns, and `words`,
a list of different strings.

A word can be **traced** on the board if you can spell it by starting on some cell and moving
from cell to cell, where each move goes to a neighbour directly above, below, left or right
(no diagonal moves, no wrapping around the edges), and no cell is used more than once within
that word. Different words may use the same cells.

Return all the words from `words` that can be traced. Each such word appears once in the
result, even if it can be traced in several ways. The order of the result does not matter. If
no word can be traced, return `[]`.

## Examples

```
Input:  board = [["o","a","a","n"],
                 ["e","t","a","e"],
                 ["i","h","k","r"],
                 ["i","f","l","v"]]
        words = ["oath", "pea", "eat", "rain"]
Output: ["eat", "oath"]          # in any order

  o → a   a   n         "oath": o(0,0) → a(0,1) → t(1,1) → h(2,1)
      ↓                 "eat":  e(1,3) → a(1,2) → t(1,1)
  e   t ← a ← e         "pea":  there is no p on the board
      ↓                 "rain": r(2,3) has no neighbour a
  i   h   k   r
  i   f   l   v
```

```
Input:  board = [["a","b"],
                 ["c","d"]]
        words = ["abcb"]
Output: []                       # it would need the b twice
```

```
Input:  board = [["a","a"]]
        words = ["a", "aa", "aaa"]
Output: ["a", "aa"]              # "aaa" needs three cells, there are only two
```

## Constraints

- `1 <= m, n <= 12`
- Every cell holds one lowercase English letter.
- `1 <= len(words) <= 30_000`
- `1 <= len(words[i]) <= 10`, lowercase English letters, and all words are different.
- Two of the tests have thousands of words with the same beginning (one has 30,000 words) on a
  board with large areas of one letter. Running a separate board search for every word, as in
  problem 41, is too slow for them.

## Your task

Fill in `Solution.findWords` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 38
```

Stuck? Go in this order: `./lc hint 38` → `explanation.md` → `reference.py`.
