# 33. Construct Binary Tree from Preorder and Inorder Traversal

**LeetCode 105** · Medium · Trees

## Problem

Two ways of listing the values of a binary tree:

- **preorder**: the node itself, then everything in its left subtree, then everything in its
  right subtree;
- **inorder**: everything in the left subtree, then the node itself, then everything in the
  right subtree.

(Both rules apply again inside each subtree.)

You are given two lists, `preorder` and `inorder`, that are the preorder and inorder listings of
the **same** tree, and all values in the tree are different. Rebuild the tree and return its
root.

Create the nodes with `TreeNode(val)`. The input always describes exactly one valid tree.

**How trees are written here:** the expected tree is shown as a list read level by level, left
to right, with `None` for a missing child (the children of a missing node are not listed, and
trailing `None`s are dropped).

## Examples

```
Input:  preorder = [3, 9, 20, 15, 7], inorder = [9, 3, 15, 20, 7]
Output: [3, 9, 20, None, None, 15, 7]

      3
     / \
    9   20
       /  \
      15   7
```

```
Input:  preorder = [1, 2], inorder = [2, 1]
Output: [1, 2]             # 2 comes before 1 in inorder, so it is the left child
```

```
Input:  preorder = [1, 2], inorder = [1, 2]
Output: [1, None, 2]       # same preorder as above, but now 2 is the right child
```

```
Input:  preorder = [-1], inorder = [-1]
Output: [-1]
```

## Constraints

- `1 <= len(preorder) <= 3000`, and `inorder` has the same length.
- `-3000 <= value <= 3000`, all values different.
- `inorder` contains exactly the values of `preorder`.
- The deepest test tree is a chain of 1,500 nodes; recursion is fine.

## Your task

Fill in `Solution.buildTree` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 33
```

Stuck? Go in this order: `./lc hint 33` → `explanation.md` → `reference.py`.
