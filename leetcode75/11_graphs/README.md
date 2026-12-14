# 11 · Graphs

## The pattern

A graph is a set of nodes plus edges between them. Almost every problem here comes down to one
skill: **visit everything reachable from a starting point exactly once**, using DFS (a stack) or
BFS (a queue) together with a `visited` set. What changes from problem to problem is how the
graph is given (a grid, an edge list, node objects) and what you record while visiting.

Two further tools cover the rest: **topological sort** for "does this dependency order exist?"
and **Union-Find** for "are these two nodes already connected?".

## Reach for it when

- the input is a grid and cells interact with their 4 neighbours (islands, flooding, water flow)
- the input is a list of pairs: edges, prerequisites, connections, friendships
- the question mentions *connected*, *reachable*, *components*, *cycle*, *order of tasks*
- you need to copy or walk a structure whose objects point at each other
- searching from every start would be too slow: search **backwards from the targets** instead

## Templates

```python
from collections import deque

# 1. Edge list -> adjacency list (undirected: add both directions)
graph = [[] for _ in range(n)]
for a, b in edges:
    graph[a].append(b)
    graph[b].append(a)

# 2. Iterative DFS (swap the stack for a deque + popleft() to get BFS)
seen = {start}
stack = [start]
while stack:
    node = stack.pop()
    for nxt in graph[node]:
        if nxt not in seen:
            seen.add(nxt)          # mark when you push, not when you pop
            stack.append(nxt)

# 3. Grid neighbours
for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
        ...

# 4. Count connected components: scan + flood fill
count = 0
for node in range(n):
    if node not in seen:
        count += 1
        flood(node)                # template 2, marks the whole component

# 5. Topological sort (Kahn): directed graph, edge a -> b means "a before b"
indegree = [0] * n
for a in range(n):
    for b in graph[a]:
        indegree[b] += 1
queue = deque(i for i in range(n) if indegree[i] == 0)
order = []
while queue:
    node = queue.popleft()
    order.append(node)
    for nxt in graph[node]:
        indegree[nxt] -= 1
        if indegree[nxt] == 0:
            queue.append(nxt)
has_cycle = len(order) < n

# 6. Union-Find
parent = list(range(n))

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]   # path halving
        x = parent[x]
    return x

def union(a, b):                         # returns False if a and b were already connected
    ra, rb = find(a), find(b)
    if ra == rb:
        return False
    parent[ra] = rb
    return True
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 42 | Number of Islands | 200 | Medium | scan + flood fill, sink visited land |
| 43 | Clone Graph | 133 | Medium | traversal + map from original to copy |
| 44 | Pacific Atlantic Water Flow | 417 | Medium | search uphill from each ocean, intersect |
| 45 | Course Schedule | 207 | Medium | cycle detection via topological sort |
| 46 | Graph Valid Tree | 261 | Medium | exactly n − 1 edges + connected |
| 47 | Number of Connected Components in an Undirected Graph | 323 | Medium | Union-Find, count successful unions |

## Python tools worth knowing cold

- `collections.deque` for BFS: `append` / `popleft` are O(1); `list.pop(0)` is O(n)
- a plain `list` as a DFS stack: `append` / `pop`
- `set` of tuples `(r, c)` for visited grid cells; `collections.defaultdict(list)` for adjacency
- Recursion: Python's default limit is 1000 frames. A recursive DFS over a long path or a big
  grid region hits it, so know the iterative form. (`sys.setrecursionlimit` exists, but an
  explicit stack is the reliable fix.)
- Negative indices do not raise: `grid[-1][c]` silently reads the last row. Always bounds-check
  before indexing.
