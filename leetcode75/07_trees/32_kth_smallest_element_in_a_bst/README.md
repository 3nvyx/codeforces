# 32. Kth Smallest Element in a BST

**LeetCode 230** · Medium · Trees

## Problem

A **binary search tree (BST)** is a binary tree where, for every node, all values in its left
subtree are smaller than the node's value and all values in its right subtree are larger.

You are given the `root` of a BST and an integer `k`. Return the `k`-th smallest value stored in
the tree. Counting starts at 1: `k = 1` asks for the smallest value, `k = n` for the largest.

**How trees are written here:** as a list read level by level, left to right, with `None` for a
missing child (the children of a missing node are not listed, and trailing `None`s are dropped).

## Examples

```
Input:  root = [3, 1, 4, None, 2], k = 1
Output: 1

    3
   / \
  1   4        values in order: 1, 2, 3, 4  →  the 1st is 1
   \
    2
```

```
Input:  root = [5, 3, 6, 2, 4, None, None, 1], k = 3
Output: 3

        5
       / \
      3   6    values in order: 1, 2, 3, 4, 5, 6  →  the 3rd is 3
     / \
    2   4
   /
  1
```

## Constraints

- The tree has `n` nodes, `1 <= k <= n <= 10_000`.
- `0 <= node.val <= 10_000`, and all values are different. Note that `0` is a possible answer.
- The deepest test tree is a chain of 1,500 nodes; recursion is fine.

## Your task

Fill in `Solution.kthSmallest` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 32
```

Stuck? Go in this order: `./lc hint 32` → `explanation.md` → `reference.py`.
