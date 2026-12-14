# Explanation: 33. Construct Binary Tree from Preorder and Inorder Traversal

## Intuition

Each list knows something the other does not:

- `preorder` knows **who the root is**: it is always the first value.
- `inorder` knows **what is left and what is right** of any node: the values before it are its
  left subtree, the values after it are its right subtree.

So: read the root from `preorder`, find it in `inorder`, and the tree splits into two smaller
problems of the same kind.

One more observation removes all list slicing. Preorder is "root, entire left subtree, entire
right subtree". If you build the tree in that same order (create the root, then finish the left
subtree completely, then the right one), you consume `preorder` strictly from left to right. A
single pointer into `preorder` is enough.

Since all values are different, a dictionary `value -> index in inorder` finds each root's
position in O(1).

## Approach

1. Build `position = {value: index}` for `inorder`.
2. Keep an iterator (or index) over `preorder`.
3. `build(lo, hi)` builds the subtree whose values are `inorder[lo..hi]`:
   - if `lo > hi`, return `None`;
   - take the next value from `preorder`, create the node, let `mid = position[value]`;
   - `node.left = build(lo, mid - 1)`, then `node.right = build(mid + 1, hi)`;
   - return the node.
4. Return `build(0, n - 1)`.

## Walkthrough

`preorder = [3, 9, 20, 15, 7]`, `inorder = [9, 3, 15, 20, 7]`

| Call | Next preorder value | Position in inorder | Splits into |
|------|---------------------|---------------------|-------------|
| `build(0, 4)` | 3  | 1 | left `(0, 0)`, right `(2, 4)` |
| `build(0, 0)` | 9  | 0 | left `(0, -1)` = None, right `(1, 0)` = None |
| `build(2, 4)` | 20 | 3 | left `(2, 2)`, right `(4, 4)` |
| `build(2, 2)` | 15 | 2 | two empty ranges |
| `build(4, 4)` | 7  | 4 | two empty ranges |

Result: 3 with left child 9 and right child 20; 20 has children 15 and 7.

## Complexity

- **Time:** O(n). One dictionary lookup and one node per value.
- **Space:** O(n) for the dictionary and the tree, plus O(h) recursion stack.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Index ranges + dictionary (this one) | O(n) | O(n) | No copying |
| `inorder.index(root)` and list slices in every call | O(n²) worst case | O(n²) worst case | Easier to get right first; slow on chain-shaped trees |
| Iterative with a stack | O(n) | O(n) | Avoids recursion, harder to follow |

## Common mistakes

- Building the right subtree before the left while sharing one preorder pointer. The next
  preorder value belongs to the left subtree (if there is one), so the tree comes out scrambled.
- Off-by-one errors when slicing: with a left subtree of size `k`, the left part of preorder is
  `preorder[1 : k + 1]`, not `preorder[:k]`.
- Calling `inorder.index(...)` inside the recursion, which quietly makes the whole thing O(n²).
- Forgetting the empty-range base case, which leads to infinite recursion or an `IndexError`.

## Pattern takeaway

**Find the root, split the rest into "left part" and "right part", recurse.** The same
divide-and-conquer shape builds a balanced BST from a sorted list and handles the
postorder + inorder variant (there the root is the *last* value, and you build right first).
