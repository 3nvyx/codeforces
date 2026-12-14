# Explanation: 68. Rotate Image

## Intuition

Rotating clockwise moves the cell at `(r, c)` to `(c, n - 1 - r)`: its old row number becomes
its distance from the right edge, and its old column number becomes its new row.

Writing each value straight into its destination would overwrite a value that has not moved
yet. But the mapping splits into two moves that are each a simple set of swaps:

1. **Transpose** (mirror across the main diagonal): `(r, c) → (c, r)`.
2. **Reverse each row** (mirror left to right): `(c, r) → (c, n - 1 - r)`.

Chain them and you get `(r, c) → (c, n - 1 - r)`, which is exactly the rotation. Each step only
swaps pairs of cells, so no extra matrix is needed.

## Approach

1. For every `i < j`, swap `matrix[i][j]` and `matrix[j][i]`.
2. Reverse every row in place.
3. Return nothing.

## Walkthrough

```
start          transpose      reverse each row
1 2 3          1 4 7          7 4 1
4 5 6    →     2 5 8    →     8 5 2
7 8 9          3 6 9          9 6 3
```

Check one cell: the `2` starts at `(0, 1)`. Transposing puts it at `(1, 0)`. Reversing row 1
puts it at `(1, 2)`. The formula says `(c, n - 1 - r) = (1, 3 - 1 - 0) = (1, 2)`. It matches.

## Complexity

- **Time:** O(n²). Every cell is touched a constant number of times.
- **Space:** O(1). Only swaps.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Build a new matrix with `new[c][n-1-r] = old[r][c]`, copy it back | O(n²) | O(n²) | Simple, but breaks the no-second-matrix rule |
| `matrix[:] = zip(*matrix[::-1])` | O(n²) | O(n²) | Neat one-liner; it does change the caller's list, but it builds a full copy first |
| Rotate four cells at a time, ring by ring | O(n²) | O(1) | One pass instead of two; the index arithmetic is easy to get wrong |
| Reverse the order of the rows, then transpose | O(n²) | O(1) | The same two flips in the other order, also clockwise |
| Transpose, then reverse each row (this one) | O(n²) | O(1) | |

The four-cell cycle, for reference: for each ring `layer` and each offset `i` along it, the
cells `(layer, i)`, `(i, last)`, `(last, last - i + layer)` and `(last - i + layer, layer)`
trade places, where `last = n - 1 - layer`.

## Common mistakes

- Transposing with both loops running over the full range. Every pair is swapped twice and the
  matrix ends up unchanged. The inner loop must start at `i + 1`.
- Reversing the list of rows (`matrix.reverse()`) *after* the transpose instead of reversing
  each row. That rotates counter-clockwise.
- Writing `matrix = rotated_copy`. That only rebinds the local name; the caller's matrix is
  untouched. Returning the copy does not help either, since the return value is ignored.
- Forgetting the centre of an odd-sized grid, or the 1×1 case, in the four-cell version. (With
  transpose + reverse they need no special handling.)

## Pattern takeaway

**Break a hard in-place rearrangement into simple reversible flips.** Rotations of a grid are
"transpose + reverse", just as rotating an array by `k` is "reverse the whole thing, then
reverse the two parts". Before coding, track one cell through the steps to confirm the
direction.
