# 28. Subtree of Another Tree

**LeetCode 572** · Easy · Trees

## Problem

You are given the roots of two binary trees, `root` and `subRoot` (each node has `val`, `left`,
`right`; a missing child is `None`).

A **subtree** of `root` is one of its nodes together with **all** of that node's descendants,
down to the leaves. Nothing may be cut off at the bottom. The whole tree counts as a subtree of
itself.

Return `True` if some subtree of `root` is identical to `subRoot` (same shape and same values in
matching positions), and `False` otherwise.

**How trees are written here:** as a list read level by level, left to right, with `None` for a
missing child (the children of a missing node are not listed, and trailing `None`s are dropped).

## Examples

```
Input:  root = [3, 4, 5, 1, 2], subRoot = [4, 1, 2]
Output: True

      3
     / \            4
    4   5          / \       the node 4 and everything under it
   / \            1   2      is exactly subRoot
  1   2
```

```
Input:  root = [3, 4, 5, 1, 2, None, None, None, None, 0], subRoot = [4, 1, 2]
Output: False

      3
     / \
    4   5         in root, the 2 has a child 0;
   / \            in subRoot the 2 is a leaf, so the trees under 4 differ
  1   2
     /
    0
```

```
Input:  root = [1, 1], subRoot = [1]
Output: True          # the upper 1 does not match (it has a child), the lower 1 does
```

## Constraints

- `root` has between `1` and `2000` nodes.
- `subRoot` has between `1` and `1000` nodes.
- `-10_000 <= node.val <= 10_000`
- The deepest test tree is a chain of 1,000 nodes; recursion is fine.

## Your task

Fill in `Solution.isSubtree` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 28
```

Stuck? Go in this order: `./lc hint 28` → `explanation.md` → `reference.py`.
