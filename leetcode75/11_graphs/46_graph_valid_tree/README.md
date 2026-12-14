# 46. Graph Valid Tree

**LeetCode 261** · Medium · Graphs

*(A subscriber-only problem on LeetCode. Everything you need is on this page.)*

## Problem

You are given `n` nodes labelled `0` to `n - 1` and a list `edges`. Each entry `edges[i] = [a, b]`
is an **undirected** edge between nodes `a` and `b` (it can be walked in both directions).

Return `True` if these edges make the graph a **tree**, otherwise `False`.

A graph is a tree when both of these hold:

1. **Connected**: starting from any node you can reach every other node. No node or group of
   nodes is cut off. A node that appears in no edge is cut off (unless it is the only node).
2. **No cycle**: there is no way to leave a node and come back to it without reusing an edge.

A single node with no edges is a tree.

## Examples

```
Input:  n = 5, edges = [[0, 1], [0, 2], [0, 3], [1, 4]]

        0
      / | \
     1  2  3
     |
     4

Output: True
```

```
Input:  n = 5, edges = [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]
Output: False         # 1 - 2 - 3 - 1 is a cycle
```

```
Input:  n = 4, edges = [[0, 1], [2, 3]]
Output: False         # no cycle, but two separate pieces
```

```
Input:  n = 1, edges = []
Output: True
```

## Constraints

- `1 <= n <= 2000`
- `0 <= len(edges) <= 5000`
- `edges[i]` has exactly two values `a` and `b`, with `0 <= a, b < n` and `a != b` (no self-loops)
- no edge is listed twice (`[0, 1]` and `[1, 0]` count as the same edge)

## Your task

Fill in `Solution.validTree` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 46
```

Stuck? Go in this order: `./lc hint 46` → `explanation.md` → `reference.py`.
