# 70. Set Matrix Zeroes

**LeetCode 73** · Medium · Math & Geometry

## Problem

You are given a grid of integers, `matrix`, with `m` rows and `n` columns. Wherever the grid
contains a `0`, its whole row and its whole column must become `0`.

Only the zeros that are in the grid **at the start** count. A cell that turns into `0` because
of this rule does not go on to wipe out its own row and column.

Do it **in place**: change the `matrix` object you were given and return nothing. The tests
look at that object after your function returns, so returning a new grid does not count.

Any solution that produces the right grid passes here, including one that uses O(m + n) extra
memory. The challenge version of the problem is to manage with O(1) extra memory.

## Examples

```
Input:  matrix = [[1, 1, 1],
                  [1, 0, 1],
                  [1, 1, 1]]

After:  matrix = [[1, 0, 1],
                  [0, 0, 0],
                  [1, 0, 1]]
```

```
Input:  matrix = [[0, 1, 2, 0],
                  [3, 4, 5, 2],
                  [1, 3, 1, 5]]

After:  matrix = [[0, 0, 0, 0],
                  [0, 4, 5, 0],
                  [0, 3, 1, 0]]
```

```
Input:  matrix = [[1, 2],
                  [3, 4]]

After:  matrix = [[1, 2],
                  [3, 4]]       # no zeros: nothing changes
```

## Constraints

- `m == len(matrix)`, `n == len(matrix[i])`
- `1 <= m, n <= 200`
- `-2**31 <= matrix[i][j] <= 2**31 - 1` (so no integer is safe to use as a "marked" value)

## Your task

Fill in `Solution.setZeroes` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 70
```

Stuck? Go in this order: `./lc hint 70` → `explanation.md` → `reference.py`.
