# Explanation: 44. Pacific Atlantic Water Flow

## Intuition

Following water downhill from each cell repeats a lot of work: neighbouring cells share most of
their paths, and each search may wander over the whole grid before it finds (or fails to find) an
ocean.

Reverse the direction. If water can flow from cell A to the ocean along some path, then walking
that path backwards from the ocean to A goes **uphill or level** at every step. So "all cells
that can reach the Pacific" is exactly "all cells reachable from the Pacific shore when you are
only allowed to step to an equal or higher neighbour". That is one graph search for the whole
ocean instead of one per cell.

Do it for both oceans and intersect.

## Approach

1. `climb(starts)`: iterative DFS seeded with all the shore cells of one ocean.
   From cell `(r, c)` move to a neighbour `(nr, nc)` if it is in bounds, unvisited and
   `heights[nr][nc] >= heights[r][c]`. Return the visited set.
2. Pacific shore = row 0 + column 0. Atlantic shore = last row + last column.
3. The answer is `climb(pacific) & climb(atlantic)`, converted to `[r, c]` lists.

The comparison is the only subtle line. In the *forward* direction water goes from high to low
(`next <= current`). The search runs *backward*, so the test is flipped: `next >= current`.

## Walkthrough

```
heights = [1, 2, 2]
          [3, 2, 3]
          [2, 4, 5]
```

Pacific search starts from the top row and left column: `(0,0) (0,1) (0,2) (1,0) (2,0)`.

- from `(0,1)` h=2: down to `(1,1)` h=2, allowed (equal). From `(1,1)`: `(2,1)` h=4 allowed,
  `(1,2)` h=3 allowed. From `(2,1)`: `(2,2)` h=5 allowed.
- Pacific set: all 9 cells.

Atlantic search starts from the bottom row and right column: `(2,0) (2,1) (2,2) (0,2) (1,2)`.

- from `(2,0)` h=2: up to `(1,0)` h=3, allowed. From `(1,0)`: `(0,0)` h=1 is lower, blocked;
  `(1,1)` h=2 is lower, blocked.
- from `(0,2)` h=2: left to `(0,1)` h=2, allowed. From `(0,1)`: `(0,0)` h=1 blocked, `(1,1)` h=2
  allowed.
- Atlantic set: everything except `(0,0)`.

Intersection: all cells except `[0, 0]`.

## Complexity

- **Time:** O(m·n). Each of the two searches adds every cell to its visited set at most once and
  looks at 4 neighbours per cell.
- **Space:** O(m·n) for the two visited sets and the stack.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Search downhill from every cell | O((m·n)²) | O(m·n) | Times out on the 200 × 200 slope test |
| Two reverse searches (this one) | O(m·n) | O(m·n) | DFS or BFS both work |
| Recursive DFS for the reverse search | O(m·n) | O(m·n) | Fine in the tests here; on a large flat grid the recursion can go 40,000 deep, so the explicit stack is safer |

A dynamic-programming sweep ("a cell reaches the Pacific if its upper or left neighbour does and
is not higher") is tempting and wrong: water may need to travel down or right first to get around
a wall before it can turn towards the Pacific.

## Common mistakes

- Using the forward comparison (`<=`) inside the reverse search, or `>` instead of `>=`. Equal
  heights must be passable.
- Running the search from one corner only instead of from the full shore (a whole row plus a
  whole column per ocean).
- Sharing one visited set between the two searches.
- Returning tuples in a set, or returning the same cell twice. The expected output is a list of
  `[r, c]` lists.
- Mixing up which edges belong to which ocean: Pacific is top + left, Atlantic is bottom + right.

## Pattern takeaway

**When "from every cell, can I reach X?" is too slow, search backwards from X.** One multi-source
search from the targets replaces many single-source searches. The same reversal solves "surrounded
regions" (start from the border) and "walls and gates" (start from all gates at once).
