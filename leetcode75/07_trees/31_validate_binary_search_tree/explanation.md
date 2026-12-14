# Explanation: 31. Validate Binary Search Tree

## Intuition

The BST rule talks about whole subtrees. Turn it around and look at it from one node's point of
view: every ancestor you passed on the way down limits you.

- Each time the path went **left** at an ancestor `a`, you must be smaller than `a`.
- Each time the path went **right** at an ancestor `a`, you must be larger than `a`.

All those limits together form one open interval `(low, high)`: the largest "must be larger
than" and the smallest "must be smaller than". So carry that interval down the tree and check
each node against it. If every node fits its interval, every ancestor/descendant pair is in the
right order, which is exactly the definition.

## Approach

`valid(node, low, high)` where `None` means "no limit on that side":

1. `node` is `None`: return `True`.
2. If `low` is set and `node.val <= low`: return `False`.
3. If `high` is set and `node.val >= high`: return `False`.
4. Return `valid(node.left, low, node.val) and valid(node.right, node.val, high)`.

Call `valid(root, None, None)`.

## Walkthrough

`root = [5, 4, 6, None, None, 3, 7]`

| Node | Allowed range `(low, high)` | Fits? |
|------|-----------------------------|-------|
| 5 | (none, none) | yes |
| 4 | (none, 5)    | yes |
| 6 | (5, none)    | yes |
| 3 | (5, 6)       | **no**: 3 is not greater than 5 |

Result: `False`. Note that 3 only fails because of the limit inherited from the root.

## Complexity

- **Time:** O(n). Each node is checked once.
- **Space:** O(h) for the recursion stack, `h` being the height of the tree.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Pass a range down (this one) | O(n) | O(h) | Checks each node on the way down |
| Inorder traversal, remember the previous value, require `current > previous` every time | O(n) | O(h) | Start `previous` as `None`, not as a number |
| For every node, compute the min and max of its subtrees | O(n²) worst case | O(h) | Correct but repeats work |

## Common mistakes

- Checking only parent against child. `[5, 4, 6, None, None, 3, 7]` and `[10, 5, 15, 2, 12]`
  both pass that check and are invalid.
- Allowing equal values (`<` where `<=` is needed). `[1, 1]` is not a BST.
- Starting with `low = -2**31` and `high = 2**31 - 1`. A single node holding one of those
  values is a valid tree, but it fails a strict comparison against the sentinel. Use `None` or
  `float("-inf")` / `float("inf")`.
- In the inorder version, initialising `previous` to the smallest 32-bit integer: same problem.

## Pattern takeaway

**When a rule involves ancestors, pass the accumulated constraint down as arguments.** Children
return answers upward (as in Maximum Depth); parents send limits downward (as here). Many tree
problems need one or the other, and some need both.
