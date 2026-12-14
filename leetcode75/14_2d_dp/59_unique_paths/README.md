# 59. Unique Paths

**LeetCode 62** · Medium · 2-D Dynamic Programming

## Problem

A robot stands in the top-left cell of a grid with `m` rows and `n` columns. It wants to reach
the bottom-right cell. At each step it may move exactly one cell **right** or one cell **down**.
It can never move left, up or diagonally, and it must stay inside the grid.

Return the number of different paths from the top-left cell to the bottom-right cell. Two paths
are different if they visit a different sequence of cells.

If the grid is a single cell, the robot is already there: that counts as 1 path.

## Examples

```
Input:  m = 3, n = 2
Output: 3

# The grid has 3 rows and 2 columns. The three paths:
#   right, down, down
#   down, right, down
#   down, down, right
```

```
Input:  m = 3, n = 7
Output: 28
```

```
Input:  m = 1, n = 5
Output: 1             # a single row: the only option is to keep moving right
```

## Constraints

- `1 <= m, n <= 100`
- the answer is at most `2_000_000_000`

## Your task

Fill in `Solution.uniquePaths` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 59
```

Stuck? Go in this order: `./lc hint 59` → `explanation.md` → `reference.py`.
