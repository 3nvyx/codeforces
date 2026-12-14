# 41. Word Search

**LeetCode 79** · Medium · Backtracking

## Problem

You are given `board`, a grid of letters with `m` rows and `n` columns, and a string `word`.

Return `True` if `word` can be **traced** on the board, and `False` otherwise. Tracing means:
start on any cell, then move from cell to cell so that the letters you visit spell `word` in
order. Each move goes to a neighbour directly above, below, left or right (no diagonal moves,
no wrapping around the edges), and no cell may be used more than once.

Upper-case and lower-case letters are different: `"a"` does not match `"A"`.

## Examples

All three use this board:

```
board = [["A","B","C","E"],
         ["S","F","C","S"],
         ["A","D","E","E"]]
```

```
Input:  word = "ABCCED"
Output: True

  A → B → C   E
          ↓
  S   F   C   S
          ↓
  A   D ← E   E
```

```
Input:  word = "SEE"
Output: True          # S(1,3) → E(2,3) → E(2,2)
```

```
Input:  word = "ABCB"
Output: False         # after A, B, C the only B nearby is the one already used
```

## Constraints

- `1 <= m, n <= 6`
- `1 <= len(word) <= 15`
- `board` and `word` contain only upper-case and lower-case English letters.

## Your task

Fill in `Solution.exist` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 41
```

Stuck? Go in this order: `./lc hint 41` → `explanation.md` → `reference.py`.
