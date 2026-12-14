# 26. Maximum Depth of Binary Tree

**LeetCode 104** · Easy · Trees

## Problem

You are given `root`, the top node of a binary tree (each node has `val`, `left`, `right`; a
missing child is `None`).

Return the tree's **maximum depth**: the number of nodes on the longest path that starts at the
root and keeps going down until it reaches a leaf. A leaf is a node with no children.

An empty tree (`root` is `None`) has depth `0`. A single node has depth `1`.

**How trees are written here:** as a list read level by level, left to right, with `None` for a
missing child (the children of a missing node are not listed, and trailing `None`s are dropped).

## Examples

```
Input:  root = [3, 9, 20, None, None, 15, 7]
Output: 3

      3
     / \
    9   20        longest path: 3 → 20 → 15 (or 7), three nodes
       /  \
      15   7
```

```
Input:  root = [1, None, 2]
Output: 2
```

```
Input:  root = []
Output: 0
```

## Constraints

- The tree has between `0` and `10_000` nodes.
- `-100 <= node.val <= 100`
- The deepest test tree is a chain of 1,500 nodes. Recursion is fine: the kit raises Python's
  recursion limit to 10,000, as LeetCode does.

## Your task

Fill in `Solution.maxDepth` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 26
```

Stuck? Go in this order: `./lc hint 26` → `explanation.md` → `reference.py`.
