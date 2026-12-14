# Hints: 42. Number of Islands

Open one at a time (click in Markdown preview, or `./lc hint 42`).

<details>
<summary>Hint 1</summary>

Think of the grid as a graph: every land cell is a node, and it has an edge to each land cell
directly above, below, left or right of it. An island is then a connected component. How do you
count components without counting the same one twice?

</details>

<details>
<summary>Hint 2</summary>

Use a flood fill: a DFS or BFS that starts at one land cell and visits everything connected to
it, marking each cell as visited. You can mark by overwriting `"1"` with `"0"` (sinking the land)
or by keeping a `set` of visited coordinates.

</details>

<details>
<summary>Hint 3</summary>

Scan every cell row by row. Whenever you meet a `"1"` that has not been visited, add 1 to the
answer and flood-fill from it so the whole island gets marked. Cells that are water or already
marked are skipped. Each cell is filled at most once, so the total work is O(m·n). Prefer an
explicit stack or queue over recursion: a big island can be tens of thousands of cells, deeper
than Python's recursion limit.

</details>
