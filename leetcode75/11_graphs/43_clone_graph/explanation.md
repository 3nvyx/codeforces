# Explanation: 43. Clone Graph

## Intuition

A deep copy needs two things: one new node per original node, and edges between the new nodes
that mirror the original edges. Because the graph has cycles, you will arrive at the same
original node from several directions. Each arrival must lead to the **same** copy.

So the whole problem is one lookup table: `copies[original] = clone`. If a node is in the table,
it has been seen and its clone exists. If not, create the clone now.

## Approach

1. If `node` is `None`, return `None`.
2. `copies = {node: Node(node.val)}` and a queue containing `node`.
3. Pop an original node `current`. For each `neighbor` in `current.neighbors`:
   - if `neighbor` is not in `copies`, create `Node(neighbor.val)`, store it, enqueue `neighbor`;
   - append `copies[neighbor]` to `copies[current].neighbors`.
4. Return `copies[node]`.

Why it is correct: every reachable node enters the queue exactly once (the dictionary check
guards it), so every original node gets exactly one clone. When a node is popped, each of its
edges is added once to its clone, always pointing at a clone. An undirected edge `a - b` is stored
on both sides in the original (`b` in `a.neighbors`, `a` in `b.neighbors`), and the loop copies
each side when it pops that endpoint, so the clone ends up with both sides too.

## Walkthrough

`adjList = [[2, 3], [1, 3], [1, 2]]` (a triangle). `1'` means "the clone of node 1".

| Pop | Neighbour | In `copies`? | Action | Clone edges so far |
|-----|-----------|--------------|--------|--------------------|
| 1 | 2 | no  | create `2'`, enqueue 2, link | `1': [2']` |
| 1 | 3 | no  | create `3'`, enqueue 3, link | `1': [2', 3']` |
| 2 | 1 | yes | link only | `2': [1']` |
| 2 | 3 | yes | link only | `2': [1', 3']` |
| 3 | 1 | yes | link only | `3': [1']` |
| 3 | 2 | yes | link only | `3': [1', 2']` |

Return `1'`. Three clones, six neighbour entries, same as the original.

## Complexity

- **Time:** O(V + E). Each node is popped once and each neighbour entry is looked at once.
- **Space:** O(V) for the dictionary and the queue (the clone itself is the required output).

## Other approaches

Recursive DFS is the same idea in fewer lines:

```python
def clone(node):
    if node in copies:
        return copies[node]
    copy = Node(node.val)
    copies[node] = copy                  # register BEFORE recursing, or a cycle recurses forever
    copy.neighbors = [clone(n) for n in node.neighbors]
    return copy
```

With at most 100 nodes the recursion depth is no concern here. On larger graphs the BFS version
avoids Python's recursion limit.

## Common mistakes

- Registering the clone in the dictionary **after** recursing into the neighbours. On any cycle
  the recursion never ends.
- Appending the original neighbour (`copy.neighbors.append(neighbor)`) or copying the list
  (`Node(node.val, node.neighbors)`). The result looks right when printed but points back into the
  original graph. That is a shallow copy.
- Creating a new node every time a value is reached. Node 3 then exists as several different
  objects and the shape is wrong.
- Forgetting the `None` input.
- Keying the dictionary by `node.val` is fine here (values are unique) but keying by the node
  object works for any graph and is the safer habit.

## Pattern takeaway

**Traversal + a map from old to new.** Any time you copy or transform a structure with shared or
cyclic references (graph, linked list with random pointers, tree with parent links), the map is
what keeps "the same thing" the same thing in the output.
