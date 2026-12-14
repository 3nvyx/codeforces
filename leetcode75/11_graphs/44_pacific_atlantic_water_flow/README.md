# 44. Pacific Atlantic Water Flow

**LeetCode 417** · Medium · Graphs

## Problem

A rectangular island is described by an `m x n` grid `heights`, where `heights[r][c]` is the
height of the cell in row `r`, column `c`.

- The **Pacific** ocean touches the island's **top** edge and **left** edge.
- The **Atlantic** ocean touches the island's **bottom** edge and **right** edge.

Rain falls on every cell. Water can move from a cell to a neighbouring cell (up, down, left or
right, never diagonally) when the neighbour's height is **less than or equal to** the current
cell's height. A cell on an edge can drain straight into the ocean that touches that edge.

Return every cell from which water can reach **both** oceans, as a list of `[r, c]` pairs. The
order of the pairs does not matter. Each qualifying cell must appear exactly once.

```
          Pacific
        ~ ~ ~ ~ ~ ~
      ~ . . . . . |
      ~ . . . . . |  Atlantic
      ~ . . . . . |
        - - - - - +
```

A corner such as the top-right cell touches both oceans by itself.

## Examples

```
Input:  heights = [
  [1, 2, 2, 3, 5],
  [3, 2, 3, 4, 4],
  [2, 4, 5, 3, 1],
  [6, 7, 1, 4, 5],
  [5, 1, 1, 2, 4]
]
Output: [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]

# e.g. cell [2, 2] (height 5): 5 -> 3 -> 2 -> 2 goes up to the top edge (Pacific),
#      and 5 -> 3 -> 1 goes right to the right edge (Atlantic).
# Cell [0, 0] (height 1) touches the Pacific but is too low to flow anywhere else.
```

```
Input:  heights = [[1]]
Output: [[0, 0]]      # a single cell touches all four edges
```

```
Input:  heights = [
  [1, 1, 1],
  [1, 0, 1],
  [1, 1, 1]
]
Output: every cell except [1, 1]
# Equal heights let water travel around the rim. The pit in the middle cannot flow uphill.
```

## Constraints

- `1 <= m, n <= 200`
- `0 <= heights[r][c] <= 100_000`

## Your task

Fill in `Solution.pacificAtlantic` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 44
```

Stuck? Go in this order: `./lc hint 44` → `explanation.md` → `reference.py`.
