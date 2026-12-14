# 34. Binary Tree Maximum Path Sum

**LeetCode 124** · Hard · Trees

## Problem

You are given `root`, the top node of a non-empty binary tree (each node has `val`, `left`,
`right`; a missing child is `None`).

A **path** is a sequence of nodes in which every two consecutive nodes are joined by a
parent–child link, and no node appears more than once. In other words: pick any two nodes (or
one node twice) and walk between them along the tree's links. A path

- contains at least one node,
- does not have to include the root,
- does not have to end at a leaf,
- may climb up to a node and come down on its other side, but it cannot fork.

The **path sum** is the sum of the values on the path. Return the largest path sum over all
paths in the tree.

**How trees are written here:** as a list read level by level, left to right, with `None` for a
missing child (the children of a missing node are not listed, and trailing `None`s are dropped).

## Examples

```
Input:  root = [1, 2, 3]
Output: 6              # path 2 → 1 → 3

    1
   / \
  2   3
```

```
Input:  root = [-10, 9, 20, None, None, 15, 7]
Output: 42             # path 15 → 20 → 7; it does not touch the root

     -10
     /  \
    9    20
        /  \
       15   7
```

```
Input:  root = [-3]
Output: -3             # a path needs at least one node, so the answer can be negative
```

## Constraints

- The tree has between `1` and `30_000` nodes.
- `-1000 <= node.val <= 1000`
- The deepest test tree is a chain of 1,500 nodes; recursion is fine.

## Your task

Fill in `Solution.maxPathSum` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 34
```

Stuck? Go in this order: `./lc hint 34` → `explanation.md` → `reference.py`.
