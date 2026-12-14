# Hints: 70. Set Matrix Zeroes

Open one at a time (click in Markdown preview, or `./lc hint 70`).

<details>
<summary>Hint 1</summary>

If you clear a row and column the moment you meet a zero, you can no longer tell the original
zeros from the ones you just wrote, and the zeros spread over the whole grid. Split the work
into two phases: first find out *which* rows and columns must be cleared, then clear them.

</details>

<details>
<summary>Hint 2</summary>

Phase one only needs one yes/no per row and one per column. Two sets (or two boolean lists)
do it in O(m + n) extra memory, and that solution passes. For O(1) extra memory, notice that
the grid already has a spare cell for every row and every column: its own first column and
first row can hold those yes/no notes.

</details>

<details>
<summary>Hint 3</summary>

O(1) version: first record two booleans, "does row 0 contain a zero?" and "does column 0
contain a zero?", because those cells are about to be overwritten with notes. Then for every
other cell `(r, c)` that is 0, set `matrix[r][0] = 0` and `matrix[0][c] = 0`. Next, for every
cell outside row 0 and column 0, set it to 0 if `matrix[r][0]` or `matrix[0][c]` is 0.
Last, clear row 0 and column 0 themselves if their booleans say so.

</details>
