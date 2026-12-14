# 25. Invert Binary Tree

**LeetCode 226** · Easy · Trees

## Problem

A binary tree is made of nodes; each node holds a value `val` and two links, `left` and `right`,
each pointing to a child node or to `None`. You are given `root`, the top node of such a tree
(or `None` for an empty tree).

Mirror the tree: at **every** node, the left and right children trade places. Return the root of
the mirrored tree. For an empty tree return `None`.

You may rearrange the given nodes or build new ones; only the final shape and values are checked.

**How trees are written here:** as a list read level by level, left to right, with `None` for a
missing child (the children of a missing node are not listed, and trailing `None`s are dropped).

## Examples

```
Input:  root = [4, 2, 7, 1, 3, 6, 9]
Output: [4, 7, 2, 9, 6, 3, 1]

        4                  4
      /   \              /   \
     2     7     →      7     2
    / \   / \          / \   / \
   1   3 6   9        9   6 3   1
```

```
Input:  root = [1, 2]
Output: [1, None, 2]      # the left child becomes a right child
```

```
Input:  root = []
Output: []                # empty tree: return None
```

## Constraints

- The tree has between `0` and `100` nodes.
- `-100 <= node.val <= 100`

## Your task

Fill in `Solution.invertTree` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 25
```

Stuck? Go in this order: `./lc hint 25` → `explanation.md` → `reference.py`.
