# 30. Binary Tree Level Order Traversal

**LeetCode 102** · Medium · Trees

## Problem

You are given `root`, the top node of a binary tree (each node has `val`, `left`, `right`; a
missing child is `None`).

Return the node values grouped by **level**: the root alone is level 0, its children are level
1, their children are level 2, and so on. The result is a list of lists, one inner list per
level from top to bottom, and inside each level the values go from left to right.

For an empty tree return `[]`.

**How trees are written here:** as a list read level by level, left to right, with `None` for a
missing child (the children of a missing node are not listed, and trailing `None`s are dropped).
Note that this input format is flat; your output must be split into one list per level and
contains no `None`s.

## Examples

```
Input:  root = [3, 9, 20, None, None, 15, 7]
Output: [[3], [9, 20], [15, 7]]

      3          level 0
     / \
    9   20       level 1
       /  \
      15   7     level 2
```

```
Input:  root = [1]
Output: [[1]]
```

```
Input:  root = []
Output: []
```

## Constraints

- The tree has between `0` and `2000` nodes.
- `-1000 <= node.val <= 1000`

## Your task

Fill in `Solution.levelOrder` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 30
```

Stuck? Go in this order: `./lc hint 30` → `explanation.md` → `reference.py`.
