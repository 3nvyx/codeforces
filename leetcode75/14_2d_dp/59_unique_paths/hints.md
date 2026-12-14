# Hints: 59. Unique Paths

Open one at a time (click in Markdown preview, or `./lc hint 59`).

<details>
<summary>Hint 1</summary>

Pick any cell that is not on the top row or the left column. The robot can only have arrived
there from two places. If you knew the number of paths to each of those two cells, what would
the number of paths to this cell be?

</details>

<details>
<summary>Hint 2</summary>

`paths(r, c) = paths(r - 1, c) + paths(r, c - 1)`: from above plus from the left. Every cell in
the top row and in the left column has exactly 1 path. Fill a table row by row (dynamic
programming). Plain recursion on this formula recomputes the same cells billions of times.

</details>

<details>
<summary>Hint 3</summary>

Create an `m x n` table filled with 1s (that already covers the top row and left column). For
`r` from 1 to `m - 1` and `c` from 1 to `n - 1`, set `table[r][c] = table[r-1][c] +
table[r][c-1]`. Return the bottom-right entry. Since each row depends only on the row above, a
single list updated in place with `row[c] += row[c-1]` is enough.

</details>
