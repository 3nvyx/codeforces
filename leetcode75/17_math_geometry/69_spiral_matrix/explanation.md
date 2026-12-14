# Explanation: 69. Spiral Matrix

## Intuition

At any moment the cells not yet read form a rectangle: rows `top..bottom`, columns
`left..right`. One lap of the spiral reads the four sides of that rectangle, and each side,
once read, is removed by moving its boundary inward. When the rectangle becomes empty, you are
done.

The only subtle part is the end of the spiral. After reading the top row and the right column,
the rectangle may already be empty in one direction: a single remaining row has no separate
"bottom row", and a single remaining column has no separate "left column". So the third and
fourth sides each need a fresh check before they are read.

## Approach

1. `top, bottom = 0, m - 1` and `left, right = 0, n - 1`.
2. While `top <= bottom` and `left <= right`:
   1. read row `top` from `left` to `right`; `top += 1`;
   2. read column `right` from `top` to `bottom`; `right -= 1`;
   3. if `top <= bottom`: read row `bottom` from `right` down to `left`; `bottom -= 1`;
   4. if `left <= right`: read column `left` from `bottom` up to `top`; `left += 1`.
3. Return the collected values.

Because each boundary moves right after its side is read, the corner cells are never read
twice: the right column starts one row below the top row that was just consumed, and so on.

## Walkthrough

```
 1  2  3  4
 5  6  7  8
 9 10 11 12
```

| step | reads | boundaries after (top, bottom, left, right) |
|------|-------|----------------------------------------------|
| right along row 0, cols 0..3 | 1 2 3 4 | 1, 2, 0, 3 |
| down col 3, rows 1..2        | 8 12    | 1, 2, 0, 2 |
| `top <= bottom`: left along row 2, cols 2..0 | 11 10 9 | 1, 1, 0, 2 |
| `left <= right`: up col 0, rows 1..1         | 5       | 1, 1, 1, 2 |
| right along row 1, cols 1..2 | 6 7     | 2, 1, 1, 2 |
| down col 2, rows 2..1        | (nothing) | 2, 1, 1, 1 |
| `top <= bottom`? 2 <= 1 is false | skipped | |
| `left <= right`: up col 1, rows 1..2 backwards | (nothing) | 2, 1, 2, 1 |

Result: `[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]`. Without the `top <= bottom` check, the third
side of the second lap would walk back along row 1 and read `6` a second time.

## Complexity

- **Time:** O(m · n). Every cell is appended once.
- **Space:** O(1) besides the output list.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Direction vectors plus a `visited` grid: step forward, turn right when the next cell is out of bounds or already visited | O(m · n) | O(m · n) | Easy to reason about; costs an extra grid (or overwrites the input with a marker) |
| Peel and rotate: take the first row, rotate the rest counter-clockwise, repeat | O(m · n · min(m, n)) | O(m · n) | Tiny to write with `zip`, fine at this size, wasteful in general |
| Four boundaries (this one) | O(m · n) | O(1) | |

## Common mistakes

- Leaving out the `if top <= bottom` / `if left <= right` checks. A single row such as
  `[[1, 2, 3, 4]]` then comes back as `[1, 2, 3, 4, 3, 2, 1]`, and a 3×5 grid repeats part of its
  middle row.
- Off-by-one in the backward ranges. `range(right, left - 1, -1)` includes `left`;
  `range(right, left, -1)` stops one short.
- Assuming the grid is square and using one size for both rows and columns.
- Moving a boundary before reading its side, or reading a corner on both of the sides that
  meet there.
- Stopping the loop with `or` instead of `and`: the rectangle is empty as soon as *either*
  direction runs out.

## Pattern takeaway

**Traversing a grid ring by ring = four boundaries that close in.** Read a side, move its
boundary, and re-check the bounds before sides three and four. The same skeleton generates a
spiral (Spiral Matrix II) and underlies the ring-by-ring version of Rotate Image.
