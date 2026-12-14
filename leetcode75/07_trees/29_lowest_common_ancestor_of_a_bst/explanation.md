# Explanation: 29. Lowest Common Ancestor of a Binary Search Tree

## Intuition

Walk down from the root. As long as `p` and `q` are both smaller than the current node, they
both live in its left subtree, so the current node is a common ancestor, but a deeper one exists
on the left. The same holds on the right when both are larger.

The first node where they do **not** fall on the same side is the answer:

- if one is smaller and one is larger, they sit in different subtrees of this node, so no node
  below can be an ancestor of both;
- if the node is `p` or `q` itself, the other one is somewhere below it, and a node counts as
  its own ancestor.

Every node visited before that point was a common ancestor, and this is the last one, so it is
the lowest.

## Approach

1. Let `lo = min(p.val, q.val)` and `hi = max(p.val, q.val)`.
2. Start with `node = root` and repeat:
   - if `hi < node.val`, go left;
   - else if `lo > node.val`, go right;
   - else (`lo <= node.val <= hi`) return `node`.

## Walkthrough

Tree `[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5]`, `p = 3`, `q = 5` (so `lo = 3`, `hi = 5`):

| Current node | Comparison | Move |
|--------------|------------|------|
| 6 | `hi = 5 < 6` | left |
| 2 | `lo = 3 > 2` | right |
| 4 | `3 <= 4 <= 5` | return node 4 |

## Complexity

- **Time:** O(h), where `h` is the height of the tree: one step down per loop round. That is
  about log n for a balanced tree and n for a chain.
- **Space:** O(1). Only one pointer moves.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| BST walk (this one) | O(h) | O(1) | Uses the ordering |
| Same idea, written recursively | O(h) | O(h) | Fine, but the loop is simpler |
| General binary-tree LCA (search both subtrees, see where the two targets meet) | O(n) | O(h) | Ignores the BST property; needed only when the tree is not ordered |

## Common mistakes

- Assuming `p.val < q.val`. The two can come in either order; use `min` and `max`.
- Continuing downward when the current node equals `p` or `q`. That node is the answer.
- Returning `node.val` instead of the node.
- Using `<=` in the "go left / go right" tests, which walks past the answer when it is `p` or
  `q` itself.

## Pattern takeaway

**In a BST, one comparison throws away half of the tree.** Before writing a full traversal on a
BST, ask whether the ordering lets you walk a single root-to-leaf path instead.
