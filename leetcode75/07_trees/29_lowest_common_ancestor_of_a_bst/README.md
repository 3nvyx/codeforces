# 29. Lowest Common Ancestor of a Binary Search Tree

**LeetCode 235** · Medium · Trees

## Problem

A **binary search tree (BST)** is a binary tree where, for every node, all values in its left
subtree are smaller than the node's value and all values in its right subtree are larger.

An **ancestor** of a node `x` is any node on the path from the root down to `x`, and `x` counts
as an ancestor of itself. The **lowest common ancestor (LCA)** of two nodes `p` and `q` is the
deepest node (the one farthest from the root) that is an ancestor of both.

You are given the `root` of a BST and two different nodes `p` and `q` that are both in the tree.
Return their lowest common ancestor. Return the **node itself**, not its value.

**How trees are written here:** as a list read level by level, left to right, with `None` for a
missing child (the children of a missing node are not listed, and trailing `None`s are dropped).
In the examples and test output, `p` and `q` are shown by their values; your function receives
the actual `TreeNode` objects.

## Examples

All three use this tree, `root = [6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]`:

```
          6
        /   \
       2     8
      / \   / \
     0   4 7   9
        / \
       3   5
```

```
Input:  p = 2, q = 8
Output: 6             # 2 is in the left part, 8 in the right part: they only meet at the root
```

```
Input:  p = 2, q = 4
Output: 2             # 2 is an ancestor of 4, and a node is an ancestor of itself
```

```
Input:  p = 3, q = 5
Output: 4
```

## Constraints

- The tree has between `2` and `100_000` nodes.
- `-1_000_000_000 <= node.val <= 1_000_000_000`
- All values are different, `p` and `q` are different nodes, and both exist in the tree.
- `p` may be larger or smaller than `q`.

## Your task

Fill in `Solution.lowestCommonAncestor` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 29
```

Stuck? Go in this order: `./lc hint 29` → `explanation.md` → `reference.py`.
