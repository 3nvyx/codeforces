# 14 · 2-D Dynamic Programming

## The pattern

Same idea as 1-D DP, but a subproblem needs **two** numbers to describe it: a row and a column
in a grid, or a position in each of two strings. The answers form a table, and each cell is
computed from a few neighbouring cells that are already known, typically the cell above, the
cell to the left and the diagonal cell between them.

The recipe does not change: define what `dp[i][j]` means in words, derive the recurrence from
the last decision, set the base row and column, fill in an order where every cell's inputs are
ready, read the answer from the right cell.

## Reach for it when

- you move through a grid with restricted moves and count paths or optimise a cost
- two strings or sequences must be compared, aligned or merged (common subsequence, edit
  distance, interleaving)
- a 1-D state is not enough: the future depends on two independent positions or quantities
  (index and remaining capacity, index and "holding a stock or not")
- the brute-force recursion has two changing arguments and revisits the same pairs

## Templates

```python
# 1. Grid paths: cell from the cell above and the cell to the left
dp = [[1] * cols for _ in range(rows)]          # first row and first column are base cases
for r in range(1, rows):
    for c in range(1, cols):
        dp[r][c] = dp[r - 1][c] + dp[r][c - 1]
answer = dp[-1][-1]

# 2. The same with one rolling row (each row reads only the row above)
row = [1] * cols
for _ in range(1, rows):
    for c in range(1, cols):
        row[c] += row[c - 1]

# 3. Two strings: dp[i][j] describes the prefixes a[:i] and b[:j]
dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]     # row 0 / column 0 = empty prefix
for i in range(1, len(a) + 1):
    for j in range(1, len(b) + 1):
        if a[i - 1] == b[j - 1]:
            dp[i][j] = dp[i - 1][j - 1] + 1              # match: diagonal
        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])   # mismatch: drop one side
answer = dp[len(a)][len(b)]

# 4. Top-down with two arguments
from functools import cache

@cache
def solve(i, j):
    if i == len(a) or j == len(b):
        return 0
    if a[i] == b[j]:
        return 1 + solve(i + 1, j + 1)
    return max(solve(i + 1, j), solve(i, j + 1))
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 59 | Unique Paths | 62 | Medium | paths(r, c) = from above + from the left |
| 60 | Longest Common Subsequence | 1143 | Medium | match → diagonal + 1, else max(up, left) |

## Python tools worth knowing cold

- Build tables with a comprehension: `[[0] * cols for _ in range(rows)]`.
  `[[0] * cols] * rows` repeats **one** row object `rows` times, so writing one cell changes
  every row.
- An extra row and column of zeros for the "empty prefix" removes most boundary `if`s; the price
  is the `i - 1` / `j - 1` shift when indexing the strings.
- `functools.cache` works with several arguments as long as they are hashable (ints, strings,
  tuples).
- Pure-Python loops handle roughly 10⁷ simple steps per second. A 1000 × 1000 table is fine;
  keep the inner loop small (local variables, no function calls) when the table gets that big.
- `math.comb(n, k)` for path-counting problems that have a closed formula.
