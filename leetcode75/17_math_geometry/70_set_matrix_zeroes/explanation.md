# Explanation: 70. Set Matrix Zeroes

## Intuition

The answer depends only on two facts per line: "did row `r` contain a zero at the start?" and
"did column `c` contain a zero at the start?". A cell ends up 0 exactly when its row or its
column says yes. So: **first collect those facts, then rewrite the grid.** Mixing the two
phases is what goes wrong, because freshly written zeros look like original ones.

Where to keep the facts?

- **O(m + n) memory:** a set of zero rows and a set of zero columns. Simple, correct, and it
  passes the tests here.
- **O(1) memory:** inside the grid. Row `r`'s fact goes in `matrix[r][0]`, column `c`'s fact in
  `matrix[0][c]`, written as a 0. This is safe for the inner cells: a marker is only ever
  written into a cell that has to become 0 anyway (it shares a row or column with a real zero).

The catch is the first row and first column themselves. Their cells now mean two things, and
`matrix[0][0]` would have to stand for both row 0 and column 0. So before writing any marker,
save two booleans: did row 0 have a zero, and did column 0 have a zero. Use the markers for
the inner part of the grid only, and finish row 0 and column 0 from the booleans.

## Approach

1. `first_row_zero` = row 0 contains a 0; `first_col_zero` = column 0 contains a 0.
2. For every inner cell (`r >= 1`, `c >= 1`) that is 0: set `matrix[r][0] = 0` and
   `matrix[0][c] = 0`.
3. For every inner cell: if `matrix[r][0] == 0` or `matrix[0][c] == 0`, set it to 0.
4. If `first_row_zero`, clear row 0. If `first_col_zero`, clear column 0.

Step 3 must come before step 4: clearing row 0 or column 0 early would destroy the markers
that step 3 still has to read.

## Walkthrough

```
start            after step 2      after step 3      after step 4
1 2 3 4          1 0 3 0           1 0 3 0           1 0 3 0
5 0 7 8          0 0 7 8           0 0 0 0           0 0 0 0
9 1 1 2    →     9 1 1 2     →     9 0 1 0     →     9 0 1 0
3 4 5 0          0 4 5 0           0 0 0 0           0 0 0 0
```

- Step 1: row 0 has no zero, column 0 has no zero, so both booleans are `False`.
- Step 2: the zeros at `(1, 1)` and `(3, 3)` write markers at `(1, 0)`, `(0, 1)`, `(3, 0)`,
  `(0, 3)`.
- Step 3: inner cells in rows 1 and 3 or columns 1 and 3 become 0.
- Step 4: nothing to do. The 1 at `(0, 0)` and the 9 at `(2, 0)` survive, as they should.

## Complexity

- **Time:** O(m · n). A constant number of passes over the grid.
- **Space:** O(1). Two booleans.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Copy the grid, read zeros from the copy, write into the original | O(m · n · (m + n)) | O(m · n) | Works; wasteful |
| Set of zero rows + set of zero columns, then one rewrite pass | O(m · n) | O(m + n) | Clean and perfectly acceptable; passes here |
| First row / first column as markers (this one) | O(m · n) | O(1) | The follow-up interviewers ask for |

## Common mistakes

- Clearing rows and columns during the scan. In a grid with a single zero, the new zeros get
  picked up later in the scan and the whole grid can end up 0.
- Marking cells with a "special" number such as `-1` or `2**31`. Every 32-bit value can
  legitimately appear in the grid, so there is no safe marker value. (A non-integer marker
  such as `None` works in Python but is not O(1)-clean in other languages.)
- In the O(1) version, letting `matrix[0][0]` speak for both row 0 and column 0. A zero in the
  first column then wipes the first row as well (or the reverse). Two separate booleans fix it.
- In the O(1) version, clearing row 0 / column 0 before the inner cells, which destroys the
  markers; or including row 0 and column 0 in the marker-driven pass.
- Returning a new grid instead of changing the one passed in.

## Pattern takeaway

**Decide first, write second; and when memory is tight, store your notes in the part of the
input you are going to overwrite anyway.** Save whatever that part originally told you (here:
two booleans) before reusing it. Game of Life uses the same trick with spare bits of each cell.
