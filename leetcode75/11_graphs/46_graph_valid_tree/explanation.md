# Explanation: 46. Graph Valid Tree

## Intuition

A tree is "connected and without cycles". Checking both directly is possible, but one counting
fact makes it much simpler:

> A connected graph on `n` nodes needs at least `n - 1` edges. If it has exactly `n - 1`, it has
> no cycle. If it has more, it has one.

Reason: start with `n` separate nodes, which is `n` pieces. Each edge can merge at most two
pieces into one, so you need `n - 1` merging edges to get down to a single piece. An edge that
does not merge two pieces connects two nodes that were already connected, and that closes a
cycle. With exactly `n - 1` edges in a connected graph, every edge must have been a merging edge,
so no edge closed a cycle.

So: **tree ⇔ exactly `n - 1` edges and connected.**

## Approach

1. If `len(edges) != n - 1`, return `False`.
2. Build an adjacency list (add each edge in both directions).
3. Traverse from node 0, collecting a `seen` set.
4. Return `len(seen) == n`.

## Walkthrough

`n = 5`, `edges = [[0, 1], [0, 2], [0, 3], [1, 4]]`

- 4 edges, `n - 1 = 4`. Continue.
- Adjacency: `0: [1, 2, 3]`, `1: [0, 4]`, `2: [0]`, `3: [0]`, `4: [1]`.

| Pop | Unseen neighbours pushed | seen |
|-----|--------------------------|------|
| 0 | 1, 2, 3 | `{0, 1, 2, 3}` |
| 3 | none (0 already seen) | same |
| 2 | none | same |
| 1 | 4 | `{0, 1, 2, 3, 4}` |
| 4 | none | same |

`len(seen) == 5` → `True`.

`n = 4`, `edges = [[0, 1], [1, 2], [2, 0]]`: 3 edges equals `n - 1`, so the count check passes.
The traversal from 0 sees `{0, 1, 2}`; node 3 is never reached → `False`. The cycle used up an
edge that would have been needed to attach node 3.

## Complexity

- **Time:** O(V + E), and since E = V - 1 after the first check, O(n).
- **Space:** O(n) for the adjacency list, `seen` and the stack.

## Other approaches

**Union-Find.** Start with every node in its own set. For each edge `[a, b]`: if `find(a) ==
find(b)`, the two are already connected, so this edge closes a cycle → `False`. Otherwise union
them. At the end the graph is a tree if exactly `n - 1` edges were merged (equivalently, one set
remains). Near-linear time, and no adjacency list needed.

**DFS with a parent argument.** Without the edge-count shortcut you can detect a cycle during the
DFS: from `node`, skip the neighbour you just came from (`parent`); meeting any other already-seen
neighbour is a cycle. Afterwards still check that all `n` nodes were seen. Recursive versions go
as deep as the longest path (up to `n`), so use an explicit stack for big inputs.

## Common mistakes

- Checking only for a cycle and forgetting connectivity (`n = 4`, edges `[[0,1],[2,3]]`), or only
  the edge count (`n = 4`, edges `[[0,1],[1,2],[2,0]]`).
- In an undirected DFS, treating the edge back to the parent as a cycle. Every edge appears in
  both adjacency lists, so `0 - 1` looks like `0 → 1 → 0` unless you skip the parent.
- Adding each edge in one direction only. The traversal then cannot walk "backwards" and misses
  nodes.
- Forgetting `n = 1` with no edges (a tree) and `n = 2` with no edges (not a tree).

## Pattern takeaway

**Tree = connected + exactly n − 1 edges.** Use the edge count to rule out most inputs for free,
then one traversal. More generally, undirected-graph questions about "pieces" and "cycles" are
answered by a traversal with a `seen` set, or by Union-Find when edges arrive one at a time.
