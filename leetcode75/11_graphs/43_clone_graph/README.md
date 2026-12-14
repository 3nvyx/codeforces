# 43. Clone Graph

**LeetCode 133** · Medium · Graphs

## Problem

A connected, undirected graph is made of `Node` objects. Each node has an integer `val` and a
list `neighbors` holding the `Node` objects it is connected to:

```python
class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
```

You receive a reference to one node of the graph. Build a **deep copy** of the whole graph and
return the copy of the node you were given.

Deep copy means:

- every node reachable from the given node gets exactly one brand-new `Node` with the same `val`;
- each new node's `neighbors` list contains the **new** nodes that correspond to the original
  node's neighbours (keep them in the same order);
- no object of the original graph appears anywhere in the copy, and the original graph is left
  exactly as it was.

If the input is `None` (empty graph), return `None`.

### How the examples are written

Examples and tests describe a graph as an adjacency list. Nodes are numbered `1..n` (the number is
the node's `val`), and entry `i` lists the neighbours of node `i + 1`. The node passed to your
function is always node 1. Because the graph is undirected, if 2 is in node 1's list then 1 is in
node 2's list.

## Examples

```
Input:  adjList = [[2, 4], [1, 3], [2, 4], [1, 3]]

        1 --- 2
        |     |
        4 --- 3

Output: a new graph with the same shape: [[2, 4], [1, 3], [2, 4], [1, 3]]
```

```
Input:  adjList = [[]]
Output: [[]]          # one node with no neighbours: return a new Node(1)
```

```
Input:  adjList = []
Output: []            # the function receives None and returns None
```

## Constraints

- The graph has between `0` and `100` nodes.
- Node values are unique: exactly `1, 2, ..., n`.
- No self-loops (a node is never its own neighbour) and no repeated edges.
- The graph is connected: every node can be reached from the given node.

## What the tests check

- the copy has the same nodes and edges as the original;
- no `Node` object is shared between the copy and the original;
- there is exactly one copy of each node (not two different objects with the same `val`);
- the original graph is unchanged after your function returns.

## Your task

Fill in `Solution.cloneGraph` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 43
```

Stuck? Go in this order: `./lc hint 43` → `explanation.md` → `reference.py`.
