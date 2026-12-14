# 68. Rotate Image

**LeetCode 48** · Medium · Math & Geometry

## Problem

You are given a square grid of integers, `matrix`, with `n` rows and `n` columns. Think of it as
a picture and turn it 90 degrees clockwise: the top row becomes the right-hand column, the
left-hand column becomes the top row, and so on.

Do it **in place**: change the `matrix` object you were given and return nothing. The tests
look at that object after your function returns, so building a rotated copy and returning it
(or assigning it to the local name `matrix`) does not count. The intended solution uses no
second matrix, only O(1) extra memory.

## Examples

```
Input:  matrix = [[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]]

After:  matrix = [[7, 4, 1],
                  [8, 5, 2],
                  [9, 6, 3]]
```

```
Input:  matrix = [[1, 2],
                  [3, 4]]

After:  matrix = [[3, 1],
                  [4, 2]]
```

```
Input:  matrix = [[5]]
After:  matrix = [[5]]          # a 1x1 grid looks the same after rotating
```

## Constraints

- `n == len(matrix) == len(matrix[i])` (always square)
- `1 <= n <= 20`
- `-1000 <= matrix[i][j] <= 1000`

## Your task

Fill in `Solution.rotate` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 68
```

Stuck? Go in this order: `./lc hint 68` → `explanation.md` → `reference.py`.
