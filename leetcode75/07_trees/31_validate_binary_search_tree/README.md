# 31. Validate Binary Search Tree

**LeetCode 98** · Medium · Trees

## Problem

You are given `root`, the top node of a binary tree (each node has `val`, `left`, `right`; a
missing child is `None`). Decide whether it is a valid **binary search tree (BST)**.

A tree is a valid BST when, for **every** node:

- every value in its left subtree is **strictly smaller** than the node's value,
- every value in its right subtree is **strictly larger** than the node's value.

"Subtree" means all descendants on that side, not only the direct child. Equal values are not
allowed anywhere, so a tree with a repeated value is never a valid BST.

Return `True` if the tree is a valid BST, otherwise `False`.

**How trees are written here:** as a list read level by level, left to right, with `None` for a
missing child (the children of a missing node are not listed, and trailing `None`s are dropped).

## Examples

```
Input:  root = [2, 1, 3]
Output: True
```

```
Input:  root = [5, 1, 4, None, None, 3, 6]
Output: False         # 4 is the right child of 5 but is smaller than 5
```

```
Input:  root = [5, 4, 6, None, None, 3, 7]
Output: False

      5
     / \
    4   6        3 < 6, so it looks fine next to its parent,
       / \       but it sits in the RIGHT subtree of 5 and 3 < 5
      3   7
```

## Constraints

- The tree has between `1` and `10_000` nodes.
- `-2_147_483_648 <= node.val <= 2_147_483_647` (the full 32-bit range, and the tests do use
  both ends of it)
- The deepest test tree is a chain of 1,500 nodes; recursion is fine.

## Your task

Fill in `Solution.isValidBST` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 31
```

Stuck? Go in this order: `./lc hint 31` → `explanation.md` → `reference.py`.
