# 35. Serialize and Deserialize Binary Tree

**LeetCode 297** · Hard · Trees

## Problem

*Serializing* means turning a data structure into a string, so it can be stored or sent
somewhere; *deserializing* means rebuilding the structure from that string.

Write a class `Codec` with two methods:

- `serialize(root)` takes the root of a binary tree (or `None` for an empty tree) and returns
  a **string**;
- `deserialize(data)` takes a string produced by `serialize` and returns the root of a tree
  with exactly the same shape and the same values as the original.

The format of the string is entirely up to you. It only has to work with your own
`deserialize`.

How the tests use it:

```python
data = Codec().serialize(root)        # must be a str
tree = Codec().deserialize(data)      # a different Codec object
```

Because the two calls happen on **different** `Codec` objects, and the original tree is wiped
in between, everything needed to rebuild the tree must be inside the string. Remembering the
tree in `self` or in a global variable does not work.

**How trees are written here:** as a list read level by level, left to right, with `None` for a
missing child (the children of a missing node are not listed, and trailing `None`s are dropped).
That is only how the tests display trees; you do not have to use this format for your string.

## Examples

```
Input:  root = [1, 2, 3, None, None, 4, 5]
Output: [1, 2, 3, None, None, 4, 5]       # the tree after serialize + deserialize

    1
   / \
  2   3          one possible string: "1,2,#,#,3,4,#,#,5,#,#"
     / \
    4   5
```

```
Input:  root = []
Output: []                                # the empty tree must survive the round trip too
```

```
Input:  root = [1, None, 2]
Output: [1, None, 2]                      # 2 must come back as a RIGHT child
```

## Constraints

- The tree has between `0` and `10_000` nodes.
- `-1000 <= node.val <= 1000` (values can be negative and can have several digits)
- The deepest test tree is a chain of 1,500 nodes; recursion is fine.

## Your task

Fill in `Codec.serialize` and `Codec.deserialize` in `solution.py`, then press **Cmd+Shift+B**
or run:

```bash
./lc test 35
```

Stuck? Go in this order: `./lc hint 35` → `explanation.md` → `reference.py`.
