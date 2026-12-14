# Explanation: 59. Unique Paths

## Intuition

Look at the **last move** into a cell `(r, c)`. It was either a move down from `(r - 1, c)` or a
move right from `(r, c - 1)`. Paths ending with a down-move and paths ending with a right-move
are different paths, and together they are all the paths, so

```
paths(r, c) = paths(r - 1, c) + paths(r, c - 1)
```

Cells in the top row can only be reached by moving right the whole way, and cells in the left
column only by moving down: 1 path each. Those are the base cases.

Two numbers identify a subproblem here (row and column), which is what makes this a 2-D DP.

## Approach

A full `m x n` table works. But each row only reads the row directly above it, so one list is
enough:

1. `row = [1] * n` is the top row.
2. For each further grid row, sweep `c` from 1 to `n - 1`: `row[c] += row[c - 1]`.
   - Just before the update, `row[c]` still holds the value from the row above (the cell above).
   - `row[c - 1]` has already been updated in this sweep (the cell to the left).
   - `row[0]` stays 1 (left column).
3. Return `row[-1]`.

## Walkthrough

`m = 3`, `n = 4`

| Grid row | row after the sweep | Meaning |
|----------|--------------------|---------|
| 0 | `[1, 1, 1, 1]` | top row: one path each |
| 1 | `[1, 2, 3, 4]` | `1+1`, `1+2`, `1+3` |
| 2 | `[1, 3, 6, 10]` | `2+1`, `3+3`, `4+6` |

Answer: 10. The table is Pascal's triangle laid on its side.

## Complexity

- **Time:** O(m·n). One addition per cell; at most 10,000 cells.
- **Space:** O(n) for the single row (O(m·n) with a full table).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Plain recursion | exponential | O(m + n) | As many calls as there are paths: over a billion for a 17 × 18 grid |
| Recursion + memo on `(r, c)` | O(m·n) | O(m·n) | Top-down version; depth at most `m + n` |
| Table / rolling row (this one) | O(m·n) | O(n) | |
| Combinatorics | O(min(m, n)) | O(1) | Every path is `m − 1` downs and `n − 1` rights in some order, so the answer is "choose which of the `m + n − 2` moves are downs": `math.comb(m + n - 2, m - 1)` |

The closed formula is the fastest, but the table is the technique that still works when the grid
gets obstacles or costs, where no formula exists.

## Common mistakes

- Plain recursion without memoization.
- Sizing the table with rows and columns swapped, or indexing `table[c][r]`. (For this problem
  the answer happens to be symmetric in `m` and `n`, which can hide the bug until a variant.)
- Initialising everything to 0 and forgetting the base row and column, giving 0.
- Off-by-one: there are `m − 1` down-moves and `n − 1` right-moves, not `m` and `n`.
- In the one-row version, sweeping right to left. Then `row[c - 1]` is still the old row and the
  recurrence is wrong.

## Pattern takeaway

**Grid DP:** `dp[r][c]` is computed from the neighbours the path could have come from, base
cases on the first row and column, filled row by row. When a row needs only the previous row,
roll the table into one list. The same frame handles obstacles (set blocked cells to 0), minimum
path sum (`min` instead of `+`) and, with strings on the axes, Longest Common Subsequence
(problem 60).
