# Explanation: 27. Same Tree

## Intuition

Two trees are the same when their roots agree and their left subtrees are the same and their
right subtrees are the same. The definition is recursive, so the code can be too: compare one
pair of nodes, then hand the two pairs of children to the same function.

Comparing lists of values is not enough, because a plain traversal forgets the shape. Walking
both trees together compares shape and values in one go.

## Approach

For a pair of nodes `(p, q)`:

1. Both `None`: return `True`. Both trees ended at the same place.
2. Exactly one is `None`: return `False`. The shapes differ.
3. `p.val != q.val`: return `False`.
4. Otherwise return `same(p.left, q.left) and same(p.right, q.right)`.

The order of the first three checks matters: test for `None` before touching `.val`.

## Walkthrough

`p = [1, 2]`, `q = [1, None, 2]`

| Pair compared | Situation | Result |
|---------------|-----------|--------|
| `p`: 1, `q`: 1 | both nodes, equal values | go on to the children |
| left children: 2 and `None` | exactly one is `None` | `False` |

`and` stops at the first `False`, so the right children are never compared. Answer: `False`.

## Complexity

- **Time:** O(min(n, m)). The walk stops at the first difference and never visits more nodes
  than the smaller tree has (plus one).
- **Space:** O(h) for the recursion stack, `h` being the height of the smaller tree.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Recursive pair walk (this one) | O(n) | O(h) | Shortest |
| Queue of `(p, q)` pairs | O(n) | O(n) | Same checks, no recursion |
| Serialize both trees **with** markers for missing children, compare the strings | O(n) | O(n) | Works, but more code and more memory |

## Common mistakes

- Comparing traversals that skip the gaps. `[1, 2]` and `[1, None, 2]` both read "1, 2" in
  preorder; `[2, 1]` and `[1, None, 2]` both read "1, 2" in inorder.
- Reading `p.val` before checking for `None`, which crashes with `AttributeError`.
- Writing `if not p or not q: return True`. That is only right when *both* are `None`.
  A compact correct form is `if not p or not q: return p is q`.

## Pattern takeaway

**Walk two trees in lockstep with one recursive function that takes a pair of nodes.** The same
skeleton solves Subtree of Another Tree (problem 28) and "is this tree symmetric?".
