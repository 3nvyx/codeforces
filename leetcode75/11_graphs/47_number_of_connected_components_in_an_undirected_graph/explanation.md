# Explanation: 47. Number of Connected Components in an Undirected Graph

## Intuition

With no edges there are `n` components, one per node. Add the edges one at a time. An edge
between two nodes in **different** components fuses them: the count drops by 1. An edge between
two nodes already in the **same** component changes nothing. So the answer is `n` minus the
number of edges that actually merged something.

The only question to answer per edge is "are these two nodes already connected?". Union-Find
(also called Disjoint Set Union) is the data structure built for exactly that.

## Approach

Union-Find stores each component as a tree of `parent` pointers. The root of the tree is the
component's representative.

1. `parent = [0, 1, ..., n - 1]`: every node is its own root. `components = n`.
2. `find(x)`: follow `parent` until you hit a node that is its own parent. While walking, point
   each node at its grandparent (path halving) so later finds are short.
3. For each edge `[a, b]`: `ra, rb = find(a), find(b)`. If `ra != rb`, attach the smaller tree's
   root under the larger one and do `components -= 1`.
4. Return `components`.

## Walkthrough

`n = 5`, `edges = [[0, 1], [3, 4], [1, 2], [0, 2]]`

| Edge | find(a), find(b) | Merge? | parent after | components |
|------|------------------|--------|--------------|------------|
| start | | | `[0, 1, 2, 3, 4]` | 5 |
| `[0, 1]` | 0, 1 | yes | `[0, 0, 2, 3, 4]` | 4 |
| `[3, 4]` | 3, 4 | yes | `[0, 0, 2, 3, 3]` | 3 |
| `[1, 2]` | 0, 2 | yes | `[0, 0, 0, 3, 3]` | 2 |
| `[0, 2]` | 0, 0 | no, same root | unchanged | 2 |

Answer: 2, the components `{0, 1, 2}` and `{3, 4}`.

## Complexity

- **Time:** O(n + E·α(n)), where α is the inverse Ackermann function, at most 4 for any input
  you will ever see. In practice: linear.
- **Space:** O(n) for `parent` and `size`.

## Other approaches

**Traversal.** Build an adjacency list (each edge in both directions). Loop over the nodes; when
a node is not yet in `seen`, add 1 to the answer and DFS/BFS from it, marking everything it
reaches. O(n + E) time and space. This is the Number of Islands loop with an adjacency list in
place of the grid. A recursive DFS goes as deep as the longest path (up to `n`), so prefer an
explicit stack on big inputs.

Both are fine in an interview. Union-Find shines when edges arrive over time and you must answer
"how many components now?" after each one.

## Common mistakes

- Returning `n - len(edges)`. That is only right when no edge is redundant; any cycle breaks it.
- Counting only nodes that appear in `edges`. Isolated nodes are components.
- In Union-Find, linking the nodes instead of their roots (`parent[a] = b`). That can detach the
  rest of `a`'s tree. Always `parent[find(a)] = find(b)`.
- Counting roots at the end with `parent[i] == i` is fine, but counting distinct values of
  `parent[i]` without calling `find` is wrong: not every node points straight at its root.
- In the traversal version, adding each edge in only one direction.

## Pattern takeaway

**Components: "scan + flood fill" or Union-Find.** Remember the Union-Find skeleton (`parent`,
`find` with path compression, union by size, a counter that drops on every successful union). It
is also the cycle check for undirected graphs: an edge whose ends share a root closes a cycle
(see Graph Valid Tree, problem 46).
