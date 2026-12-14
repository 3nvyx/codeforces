# 47. Number of Connected Components in an Undirected Graph

**LeetCode 323** · Medium · Graphs

*(A subscriber-only problem on LeetCode. Everything you need is on this page.)*

## Problem

You are given `n` nodes labelled `0` to `n - 1` and a list `edges`. Each entry `edges[i] = [a, b]`
is an **undirected** edge between nodes `a` and `b`.

A **connected component** is a group of nodes in which every node can reach every other node of
the group by walking along edges, and which cannot be made any bigger. Every node belongs to
exactly one component. A node that appears in no edge is a component by itself.

Return the number of connected components.

## Examples

```
Input:  n = 5, edges = [[0, 1], [1, 2], [3, 4]]

        0 --- 1 --- 2        3 --- 4

Output: 2
```

```
Input:  n = 5, edges = [[0, 1], [1, 2], [2, 3], [3, 4]]
Output: 1             # one chain containing everything
```

```
Input:  n = 4, edges = [[0, 1]]
Output: 3             # {0, 1}, {2} and {3}: nodes without edges still count
```

## Constraints

- `1 <= n <= 2000`
- `0 <= len(edges) <= 5000`
- `edges[i]` has exactly two values `a` and `b`, with `0 <= a, b < n` and `a != b` (no self-loops)
- no edge is listed twice (`[0, 1]` and `[1, 0]` count as the same edge)

## Your task

Fill in `Solution.countComponents` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 47
```

Stuck? Go in this order: `./lc hint 47` → `explanation.md` → `reference.py`.
