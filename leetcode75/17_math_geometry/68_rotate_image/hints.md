# Hints: 68. Rotate Image

Open one at a time (click in Markdown preview, or `./lc hint 68`).

<details>
<summary>Hint 1</summary>

Follow one cell. In a 3×3 grid the value at row 0, column 1 ends up at row 1, column 2. In
general the cell at `(r, c)` moves to `(c, n - 1 - r)`. Writing straight into the destination
destroys what was there, so look for a way to get that mapping out of simpler moves that are
easy to do in place.

</details>

<details>
<summary>Hint 2</summary>

A 90° rotation is two mirror flips in a row, and each flip is just a set of swaps. Transposing
(mirroring across the main diagonal) sends `(r, c)` to `(c, r)`. What second flip turns
`(c, r)` into `(c, n - 1 - r)`?

</details>

<details>
<summary>Hint 3</summary>

Step 1, transpose: for every pair `i < j`, swap `matrix[i][j]` with `matrix[j][i]` (only the
cells above the diagonal, otherwise each swap is done twice and cancels out). Step 2: reverse
every row in place. Check the result on the 3×3 example; if it came out counter-clockwise, you
reversed the order of the rows instead of the contents of each row.

</details>
