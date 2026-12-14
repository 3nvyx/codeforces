# 27. Same Tree

**LeetCode 100** · Easy · Trees

## Problem

You are given the roots `p` and `q` of two binary trees (each node has `val`, `left`, `right`;
a missing child is `None`).

Return `True` if the two trees are the same, `False` otherwise. Two trees are the same when they
have exactly the same shape **and** every pair of nodes in matching positions holds the same
value.

Two empty trees are the same. An empty tree and a non-empty tree are not.

**How trees are written here:** as a list read level by level, left to right, with `None` for a
missing child (the children of a missing node are not listed, and trailing `None`s are dropped).

## Examples

```
Input:  p = [1, 2, 3], q = [1, 2, 3]
Output: True
```

```
Input:  p = [1, 2], q = [1, None, 2]
Output: False

    1         1
   /           \        same values, but the 2 hangs on different sides
  2             2
```

```
Input:  p = [1, 2, 1], q = [1, 1, 2]
Output: False          # same shape, different values in matching positions
```

## Constraints

- Each tree has between `0` and `100` nodes.
- `-10_000 <= node.val <= 10_000`

## Your task

Fill in `Solution.isSameTree` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 27
```

Stuck? Go in this order: `./lc hint 27` → `explanation.md` → `reference.py`.
