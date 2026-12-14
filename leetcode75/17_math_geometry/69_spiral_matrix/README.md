# 69. Spiral Matrix

**LeetCode 54** · Medium · Math & Geometry

## Problem

You are given a grid of integers, `matrix`, with `m` rows and `n` columns (not necessarily
square). Read it in clockwise spiral order and return the values as one flat list.

Spiral order means: start at the top-left cell and go right along the top row; at the end turn
and go down the last column; then left along the bottom row; then up the first column; and keep
circling inward like that, never visiting a cell twice, until every cell has been read.

The result must contain every value exactly once (`m * n` values), in that order.

## Examples

```
Input:  matrix = [[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]]
Output: [1, 2, 3, 6, 9, 8, 7, 4, 5]
```

```
Input:  matrix = [[1,  2,  3,  4],
                  [5,  6,  7,  8],
                  [9, 10, 11, 12]]
Output: [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
```

```
Input:  matrix = [[1], [2], [3]]
Output: [1, 2, 3]               # a single column: just top to bottom
```

```
Input:  matrix = [[7]]
Output: [7]
```

## Constraints

- `m == len(matrix)`, `n == len(matrix[i])`
- `1 <= m, n <= 10`
- `-100 <= matrix[i][j] <= 100`

## Your task

Fill in `Solution.spiralOrder` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 69
```

Stuck? Go in this order: `./lc hint 69` → `explanation.md` → `reference.py`.
