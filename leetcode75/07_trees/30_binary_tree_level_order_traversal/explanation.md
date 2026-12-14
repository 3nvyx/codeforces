# Explanation: 30. Binary Tree Level Order Traversal

## Intuition

A queue hands nodes back in the order they were added. If a whole level is in the queue and
you add each node's children to the back while removing the nodes from the front, then by the
time the level is used up, the queue holds exactly the next level, in left-to-right order.

So the queue always holds one complete level at the start of each round. Its length at that
moment is the size of the level, which tells you where to cut the output.

## Approach

1. If `root` is `None`, return `[]`.
2. Put `root` in a `deque`.
3. While the queue is not empty:
   - create an empty list `level`;
   - repeat `len(queue)` times (the length *before* the round starts): pop a node from the
     left, append its value to `level`, append its left child and then its right child to the
     queue if they exist;
   - append `level` to the result.

## Walkthrough

`root = [3, 9, 20, None, None, 15, 7]`

| Round | Queue at the start | `level` | Queue at the end |
|-------|--------------------|---------|------------------|
| 1 | `[3]`      | `[3]`      | `[9, 20]` |
| 2 | `[9, 20]`  | `[9, 20]`  | `[15, 7]` |
| 3 | `[15, 7]`  | `[15, 7]`  | `[]` |

Result: `[[3], [9, 20], [15, 7]]`.

## Complexity

- **Time:** O(n). Each node enters and leaves the queue once.
- **Space:** O(n). The queue holds at most one level (up to about n/2 nodes), and the output
  holds all n values.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| BFS with a queue (this one) | O(n) | O(n) | The natural fit |
| DFS that carries the depth: `result[depth].append(node.val)`, visiting left before right | O(n) | O(n) | Add a new inner list the first time a depth is reached |

## Common mistakes

- Using `list.pop(0)` as the queue. It shifts every remaining element, so each pop is O(n).
  `collections.deque.popleft()` is O(1).
- Writing `for _ in range(len(queue))` is correct because `range` reads the length once.
  Writing `while i < len(queue)` re-reads a length that is growing and merges the levels.
- Adding `None` children to the queue and then reading `.val` on them.
- Forgetting the empty tree: with `root = None` the first pop crashes unless you return early.
- Returning one flat list instead of a list per level.

## Pattern takeaway

**"Level by level" or "nearest first" means BFS with a queue, processed one level per round.**
The same loop solves right-side view, zigzag order, minimum depth, and shortest paths in grids.
