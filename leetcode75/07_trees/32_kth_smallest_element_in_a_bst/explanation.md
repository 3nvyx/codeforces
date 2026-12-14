# Explanation: 32. Kth Smallest Element in a BST

## Intuition

An inorder traversal handles a node's left subtree, then the node, then its right subtree. In a
BST the left subtree holds exactly the smaller values and the right subtree the larger ones, so
inorder visits the values in ascending order. The `k`-th node visited is the `k`-th smallest.

With an explicit stack you can stop the moment you reach it, instead of finishing the walk.

## Approach

1. `stack = []`, `node = root`.
2. While there is a current node or the stack is not empty:
   - push `node` and move to `node.left`, again and again, until `node` is `None`;
   - pop the top of the stack: it is the smallest value not yet visited;
   - decrease `k` by 1; if `k == 0`, return that value;
   - set `node` to the popped node's right child.

## Walkthrough

`root = [5, 3, 6, 2, 4, None, None, 1]`, `k = 3`

| Step | Action | Stack afterwards (top on the right) | k |
|------|--------|-------------------------------------|---|
| 1 | go left from 5: push 5, 3, 2, 1 | 5, 3, 2, 1 | 3 |
| 2 | pop 1 (1st smallest); it has no right child | 5, 3, 2 | 2 |
| 3 | pop 2 (2nd smallest); no right child | 5, 3 | 1 |
| 4 | pop 3 (3rd smallest) | 5 | 0 → return **3** |

The nodes 4, 5 and 6 are never visited.

## Complexity

- **Time:** O(h + k). Reaching the smallest value takes up to `h` steps (the height), then one
  pop per counted value.
- **Space:** O(h) for the stack.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Iterative inorder with early stop (this one) | O(h + k) | O(h) | Does the least work |
| Recursive inorder into a list, return `values[k - 1]` | O(n) | O(n) | Simplest; always walks the whole tree |
| Collect all values in any order and sort | O(n log n) | O(n) | Ignores that the tree is already ordered |
| Store subtree sizes in the nodes | O(h) per query | O(n) | Worth it only if the tree is queried many times between changes |

## Common mistakes

- Off by one: `k` starts at 1, list indexes start at 0, so it is `values[k - 1]`.
- Truthiness checks on the answer, such as `result = left_result or ...` or `if found:`. The
  value `0` is a valid answer and is falsy. Compare with `None` explicitly.
- In a recursive version, forgetting to stop the traversal once the answer is found, or keeping
  the counter in a local variable that each call resets.

## Pattern takeaway

**Inorder traversal of a BST = sorted order.** Whenever a BST question mentions rank, order,
"next larger" or "sorted", think inorder first. Keep the stack-based version in your fingers; it
is the one that lets you pause and stop.
