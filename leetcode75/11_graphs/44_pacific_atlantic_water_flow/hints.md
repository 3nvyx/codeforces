# Hints: 44. Pacific Atlantic Water Flow

Open one at a time (click in Markdown preview, or `./lc hint 44`).

<details>
<summary>Hint 1</summary>

Starting a search from every cell and following the water downhill works, but each search can
cover most of the grid: 40,000 cells times up to 40,000 steps is too slow. Turn the question
around. Instead of asking "where can the water from this cell end up?", ask "which cells can
drain into this ocean?"

</details>

<details>
<summary>Hint 2</summary>

Run a graph search (DFS or BFS) that starts from all the cells on an ocean's shore at once and
walks **uphill**: from a cell, step to a neighbour whose height is greater than or equal to the
current height. Every cell this search reaches can send water back down the same path to that
ocean. Two searches, one per ocean, each visit every cell at most once.

</details>

<details>
<summary>Hint 3</summary>

Build the Pacific start set (row 0 and column 0) and the Atlantic start set (last row and last
column). For each ocean, keep a `visited` set seeded with its start cells and a stack; pop a
cell, and push every in-bounds, unvisited neighbour with `heights[neighbour] >= heights[cell]`.
The answer is every cell that is in both visited sets, returned as `[r, c]` lists.

</details>
