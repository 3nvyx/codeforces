# Explanation: 26. Maximum Depth of Binary Tree

## Intuition

The longest downward path from a node goes through one of its children. So it is "this node"
plus the longest downward path of whichever subtree is deeper. That sentence is already the
algorithm: the depth of a tree is defined in terms of the depths of its two smaller subtrees.

## Approach

1. If `root` is `None`, return `0`.
2. Compute the depth of the left subtree and of the right subtree (two recursive calls).
3. Return `1 + max(left_depth, right_depth)`.

## Walkthrough

`root = [3, 9, 20, None, None, 15, 7]`. Answers come back from the bottom up:

| Node | Left depth | Right depth | Returns |
|------|------------|-------------|---------|
| 9    | 0 | 0 | 1 |
| 15   | 0 | 0 | 1 |
| 7    | 0 | 0 | 1 |
| 20   | 1 | 1 | 2 |
| 3    | 1 | 2 | **3** |

## Complexity

- **Time:** O(n). Each node is visited once.
- **Space:** O(h) for the recursion stack, `h` being the height of the tree (n for a chain,
  about log n for a balanced tree).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Recursive DFS (this one) | O(n) | O(h) | Three lines |
| BFS, one round per level | O(n) | O(width) | Count how many levels the queue goes through |
| Stack of `(node, depth)` pairs | O(n) | O(h) | DFS without recursion; keep the largest depth seen |

## Common mistakes

- Adding the two subtree depths (`1 + left + right`): that counts nodes, not levels.
- Using `min` instead of `max`, which finds the nearest gap instead of the deepest leaf.
- Returning `1` for an empty tree, or counting edges instead of nodes: both are off by one.
  Check `[]` → 0 and `[1]` → 1.

## Pattern takeaway

**Post-order thinking: "what do I need from my children to answer for myself?"** Here the answer
is one number per child. Max Path Sum (problem 34) uses the same idea with a smarter number.
