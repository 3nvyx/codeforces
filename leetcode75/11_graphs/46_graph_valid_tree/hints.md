# Hints: 46. Graph Valid Tree

Open one at a time (click in Markdown preview, or `./lc hint 46`).

<details>
<summary>Hint 1</summary>

Two things can go wrong: the graph has a cycle, or it falls apart into more than one piece. Draw
a few trees with 2, 3, 4 and 5 nodes and count their edges. What do you notice? What must be true
about a graph that has more edges than that? Fewer?

</details>

<details>
<summary>Hint 2</summary>

A tree on `n` nodes always has exactly `n - 1` edges. So check the edge count first. If it is
`n - 1`, a single traversal (DFS or BFS) from node 0 over an adjacency list settles the rest.
Union-Find is the other classic tool: an edge whose two ends are already in the same set closes
a cycle.

</details>

<details>
<summary>Hint 3</summary>

If `len(edges) != n - 1`, return `False`. Otherwise build an adjacency list with each edge added
in both directions, start a DFS/BFS at node 0 with a `seen` set, and return whether `seen` ends
up containing all `n` nodes. With exactly `n - 1` edges, a connected graph cannot contain a
cycle, so you do not need a separate cycle check.

</details>
