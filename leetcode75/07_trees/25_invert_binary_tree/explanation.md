# Explanation: 25. Invert Binary Tree

## Intuition

A mirror image swaps left and right everywhere. "Everywhere" in a tree means "at every node", so
it is enough to visit each node once and swap its two child links. Recursion visits every node
for free: handle one node, let the recursive calls handle the two subtrees.

Why this is correct: after the two recursive calls, each subtree is a correct mirror image of
itself. Swapping them puts the mirrored right subtree on the left and the mirrored left subtree
on the right, which is exactly the mirror image of the whole tree.

## Approach

1. If `root` is `None`, return `None` (an empty tree is its own mirror image).
2. Invert the right subtree and the left subtree (two recursive calls).
3. Store the inverted right subtree in `root.left` and the inverted left subtree in `root.right`.
4. Return `root`.

## Walkthrough

`root = [4, 2, 7, 1, 3, 6, 9]`. Calls finish from the bottom up:

| Call on node | Its children before | Its children after |
|--------------|---------------------|--------------------|
| 1, 3, 6, 9 (leaves) | `None`, `None` | `None`, `None` |
| 7 | 6, 9 | 9, 6 |
| 2 | 1, 3 | 3, 1 |
| 4 | 2, 7 | 7, 2 |

Result: `[4, 7, 2, 9, 6, 3, 1]`.

## Complexity

- **Time:** O(n). Every node is visited once and gets one swap.
- **Space:** O(h) for the recursion stack, where `h` is the height of the tree (about log n for
  a balanced tree, n for a chain).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Recursive DFS (this one) | O(n) | O(h) | Shortest to write |
| Queue or stack of nodes | O(n) | O(n) | Pop a node, swap its children, push the children. No recursion |

## Common mistakes

- Swapping only at the root. Every node must be swapped, all the way down.
- Overwriting a link too early:
  `root.left = invert(root.right)` followed by `root.right = invert(root.left)` inverts the
  *new* left subtree a second time and loses the old one. Use
  `root.left, root.right = invert(root.right), invert(root.left)` or a temporary variable.
- Forgetting `return root`, so the function returns `None`.
- Swapping the two children's *values* instead of the links. That breaks as soon as the two
  subtrees have different shapes.

## Pattern takeaway

**Solve the two subtrees, then combine at the node.** Almost every tree problem in this group is
this same three-line skeleton: a base case for `None`, two recursive calls, one line of work.
