# Explanation: 34. Binary Tree Maximum Path Sum

## Intuition

Look at any path and find its highest node, call it the *top*. The path consists of the top,
plus possibly a straight run down into its left subtree, plus possibly a straight run down into
its right subtree. Those two runs are independent of each other, so for a fixed top:

    best path with this top = top.val + best downward run on the left (or nothing)
                                      + best downward run on the right (or nothing)

"Or nothing" means: if the best run on a side is negative, leave that side out (count 0).

So if every node could tell you its best *downward run* (a path starting at that node and going
only down), you could compute the best path for every top and take the maximum. And the best
downward run is easy to compute from the children:

    run(node) = node.val + max(run(left), run(right), 0)

It keeps **one** side only, because a run that the parent extends must stay a single line.

That is the whole trick: the function **returns** one thing (the best run, for the parent to
use) and **records** another (the best path that turns here, which is a candidate answer).

## Approach

1. `best = root.val` (any path is at least one node, so this is a valid starting candidate).
2. `gain(node)`:
   - `None` → return `0`;
   - `left = max(gain(node.left), 0)`, `right = max(gain(node.right), 0)`;
   - `best = max(best, node.val + left + right)`;
   - return `node.val + max(left, right)`.
3. Call `gain(root)` and return `best`.

Every path has exactly one top, and each node is considered as a top exactly once, so no path
is missed.

## Walkthrough

`root = [-10, 9, 20, None, None, 15, 7]` (post-order: children before parents)

| Node | `left` | `right` | Path turning here | `best` so far | Returns |
|------|--------|---------|-------------------|---------------|---------|
| 9    | 0  | 0  | 9                 | 9  | 9 |
| 15   | 0  | 0  | 15                | 15 | 15 |
| 7    | 0  | 0  | 7                 | 15 | 7 |
| 20   | 15 | 7  | 20 + 15 + 7 = 42  | **42** | 20 + 15 = 35 |
| -10  | 9  | 35 | -10 + 9 + 35 = 34 | 42 | 25 |

Answer: 42. (`best` starts at -10, the root's value.)

## Complexity

- **Time:** O(n). Each node is visited once with constant work.
- **Space:** O(h) for the recursion stack, `h` being the height of the tree.

## Common mistakes

- Returning `node.val + left + right` to the parent. That would let a path fork: come up one
  side, go down the other, **and** continue to the parent. Only one side may be passed up.
- Starting `best` at `0`. With all-negative trees such as `[-3]` the answer is negative.
- Not cutting negative runs to 0. In `[1, -5, 2, None, None, None, 3]` the best path is
  `1 → 2 → 3`; adding the `-5` branch can only hurt.
- Cutting too much: dropping every negative *node*. A negative node can be worth crossing, as
  in `[10, -5, None, 20]`, where `10 → -5 → 20` sums to 25. Only a negative *run total* is
  dropped.
- Returning the result of `gain(root)`. That is the best path starting at the root, which is
  not what is asked.

## Pattern takeaway

**Return one thing, track another.** When the answer can "turn" at any node (longest path /
diameter, maximum path sum, longest same-value path), let the recursion return the best
*one-sided* value for the parent, and update a separate best using *both* sides at each node.
