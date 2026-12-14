# 42. Number of Islands

**LeetCode 200** · Medium · Graphs

## Problem

You are given a rectangular map `grid` with `m` rows and `n` columns. Every cell holds the
**string** `"1"` (land) or `"0"` (water). Note that these are one-character strings, not integers.

Two land cells belong to the same island when they touch **horizontally or vertically**.
Diagonal contact does not connect them. An island is a maximal group of land cells connected this
way. Everything outside the grid counts as water.

Return the number of islands.

## Examples

```
Input:  grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1             # all the land is one connected piece
```

```
Input:  grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3             # top-left block, the single cell in the middle, bottom-right pair
```

```
Input:  grid = [
  ["1","0"],
  ["0","1"]
]
Output: 2             # the two cells only touch diagonally
```

## Constraints

- `1 <= m, n <= 300` where `m = len(grid)` and `n = len(grid[0])`
- every `grid[r][c]` is `"0"` or `"1"`
- You may modify `grid` if that helps (the tests give you a private copy).

## Your task

Fill in `Solution.numIslands` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 42
```

Stuck? Go in this order: `./lc hint 42` → `explanation.md` → `reference.py`.
