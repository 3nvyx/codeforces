# 17 · Math & Geometry

## The pattern

These are grid problems solved with index arithmetic rather than a clever data structure. Three
ideas cover the group:

1. **Know where a cell goes.** Write down the mapping `(row, col) → (new row, new col)` for one
   concrete cell before coding. Rotations and mirrors are compositions of two simple moves:
   transpose (swap across the diagonal) and reverse.
2. **Peel layers.** Walk the outer ring, then shrink four boundaries (`top`, `bottom`, `left`,
   `right`) and repeat. The bugs live in the last layer, when it is a single row or column.
3. **Reuse the grid as memory.** When the task says "in place" or "O(1) extra space", the
   matrix's own first row and column (or a spare bit of each cell) can hold your notes, as long
   as you read them before overwriting them.

"In place" means the caller's matrix object must change. `matrix = something_new` only rebinds
your local name; assign into `matrix[i][j]` (or `matrix[i] = ...`, `matrix[:] = ...`) instead.

## Reach for it when

- the input is a 2D grid and the task is to rotate, flip, traverse in an unusual order, or
  rewrite it under a rule
- the statement says "in place" or forbids a second matrix
- small cases matter: 1×1, one row, one column, and non-square shapes break most first drafts

## Templates

```python
rows, cols = len(matrix), len(matrix[0])

# 1. Transpose a square matrix in place (j starts at i + 1, or every swap is undone)
for i in range(rows):
    for j in range(i + 1, rows):
        matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

# 2. Mirrors
for row in matrix:
    row.reverse()              # left <-> right
matrix.reverse()               # top <-> bottom
# transpose, then reverse each row    = 90 degrees clockwise
# transpose, then matrix.reverse()    = 90 degrees counter-clockwise

# 3. Layer by layer with four shrinking boundaries
top, bottom, left, right = 0, rows - 1, 0, cols - 1
while top <= bottom and left <= right:
    ...                        # handle the ring, re-checking the bounds before the 3rd and 4th side
    top += 1; bottom -= 1; left += 1; right -= 1

# 4. Walking with direction vectors (right, down, left, up = clockwise)
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]
d = 0
dr, dc = DIRS[d]
d = (d + 1) % 4                # turn right

# 5. First row / first column as flags
if matrix[r][c] == 0:
    matrix[r][0] = 0           # "row r must be cleared"
    matrix[0][c] = 0           # "column c must be cleared"
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 68 | Rotate Image | 48 | Medium | transpose, then reverse each row |
| 69 | Spiral Matrix | 54 | Medium | four boundaries that shrink |
| 70 | Set Matrix Zeroes | 73 | Medium | first row and column as markers |

## Python tools worth knowing cold

- `a, b = b, a` swaps without a temporary; works on `matrix[i][j], matrix[j][i]` too
- `row.reverse()` and `matrix.reverse()` reverse in place; `row[::-1]` makes a copy
- `zip(*matrix)` yields the columns (a transposed *copy*, as tuples)
- `range(a, b, -1)` counts down and stops before `b`
- `[[0] * cols for _ in range(rows)]` builds a grid; `[[0] * cols] * rows` repeats one row object
