# 12 · Advanced Graphs

## The pattern

The graph is not handed to you: you have to **discover the nodes and edges from the input**, and
then run a standard algorithm on the graph you built. In this group the algorithm is
**topological sort**: put the nodes of a directed graph in a line so that every edge points
forward. It exists exactly when the graph has no cycle.

Modelling is most of the work. Decide what the nodes are, what one edge means ("x must come
before y"), and which nodes exist even though no edge touches them.

## Reach for it when

- the input gives pairwise facts of the form "x before y", "x depends on y", "x beats y"
- you must produce an order consistent with all the facts, or decide that none exists
- the facts are hidden inside another structure (a sorted word list, build rules, recipes)
- several answers may be valid: a topological order is usually not unique

## Templates

```python
from collections import deque

# 1. Build the graph. Register EVERY node first, then add each edge once.
after = {node: set() for node in all_nodes}      # node -> nodes that must come later
indegree = {node: 0 for node in all_nodes}
for x, y in facts:                               # x before y
    if y not in after[x]:                        # a repeated fact must not be counted twice
        after[x].add(y)
        indegree[y] += 1

# 2. Kahn's algorithm (BFS topological sort)
queue = deque(node for node in indegree if indegree[node] == 0)
order = []
while queue:
    node = queue.popleft()
    order.append(node)
    for nxt in after[node]:
        indegree[nxt] -= 1
        if indegree[nxt] == 0:
            queue.append(nxt)
if len(order) < len(indegree):
    ...                                          # leftover nodes sit on a cycle: no valid order

# 3. DFS topological sort (post-order, then reverse)
UNSEEN, ON_PATH, DONE = 0, 1, 2
state = {node: UNSEEN for node in all_nodes}
finished = []

def visit(node):                                 # returns False if a cycle is found
    if state[node] == ON_PATH:
        return False
    if state[node] == DONE:
        return True
    state[node] = ON_PATH
    for nxt in after[node]:
        if not visit(nxt):
            return False
    state[node] = DONE
    finished.append(node)
    return True

ok = all(visit(node) for node in all_nodes)
order = finished[::-1]

# 4. Python's for/else: the else block runs only if the loop did not break
for a, b in zip(word1, word2):
    if a != b:
        ...                                      # first difference
        break
else:
    ...                                          # no difference in the shared prefix
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 48 | Alien Dictionary | 269 | Hard | first differing letters of adjacent words → edges, then topological sort |

## Python tools worth knowing cold

- `zip(words, words[1:])` for adjacent pairs; `zip(a, b)` stops at the shorter string
- dict of sets for adjacency; `collections.deque` for the queue
- `for ... else` to detect "the loop never hit `break`"
- `"".join(order)` to turn a list of letters into the answer string
- Related algorithms you will meet under the same heading on LeetCode (not needed for this
  kit's problem): Dijkstra's shortest path with `heapq`, and minimum spanning trees with
  Union-Find (Kruskal) or a heap (Prim).
