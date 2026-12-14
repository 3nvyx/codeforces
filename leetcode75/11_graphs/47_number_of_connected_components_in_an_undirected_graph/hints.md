# Hints: 47. Number of Connected Components in an Undirected Graph

Open one at a time (click in Markdown preview, or `./lc hint 47`).

<details>
<summary>Hint 1</summary>

Start from the situation with no edges: `n` nodes, `n` components. What happens to the number of
components when you add one edge? There are two cases, depending on whether its two ends were
already connected to each other.

</details>

<details>
<summary>Hint 2</summary>

Either tool works. Traversal: build an adjacency list, then count how many times you have to
start a new DFS/BFS to cover all nodes (exactly the island-counting loop from problem 42).
Union-Find: keep a `parent` array, and for each edge merge the sets of its two ends.

</details>

<details>
<summary>Hint 3</summary>

Union-Find version: `parent[i] = i` for all nodes and `components = n`. Write `find(x)` that
follows `parent` up to the root (shortening the path as it goes). For each edge `[a, b]`, compute
the two roots. If they differ, point one root at the other and decrease `components` by 1. If
they are the same, the edge joins nothing new and the count stays. Return `components`.

</details>
