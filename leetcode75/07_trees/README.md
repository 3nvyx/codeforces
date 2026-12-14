# 07 · Trees

## The pattern

A binary tree is a node plus two smaller trees. Almost every tree problem is solved by one of
two walks:

- **DFS (recursion):** solve the problem for the left and right subtree, then combine the two
  answers at the node. Information flows **up** through return values and **down** through
  arguments.
- **BFS (a queue):** visit the tree level by level, nearest nodes first.

A **binary search tree (BST)** adds an ordering: everything in the left subtree is smaller than
the node, everything in the right subtree is larger. That gives two extra tools: an inorder
traversal reads the values in sorted order, and one comparison tells you which half to go into.

## Reach for it when

- the answer for a node depends only on the answers for its children → post-order DFS
- a node must respect limits set by its ancestors → pass the limits down as arguments
- the question says "level", "row", "depth by depth", "nearest" → BFS
- it is a BST and the question involves order, rank or range → inorder, or walk one path
- the best answer may "turn" at any node (paths, diameters) → return a one-sided value, track
  the two-sided best separately

## How trees are written in this kit

```python
from lckit import TreeNode

# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
```

READMEs and test output show a tree as a list read level by level, left to right, with `None`
for a missing child. The children of a missing node are not listed, and trailing `None`s are
dropped:

```
[3, 9, 20, None, None, 15, 7]          3
                                      / \
                                     9   20
                                        /  \
                                       15   7
```

To experiment in your own script (`./lc run N`), `from lckit import build_tree, tree_values`
converts between the two forms.

## Templates

```python
# 1. Post-order DFS: combine the children's answers
def depth(node):
    if node is None:
        return 0                          # base case: empty tree
    return 1 + max(depth(node.left), depth(node.right))

# 2. Pass limits down (Validate BST)
def valid(node, low, high):
    if node is None:
        return True
    if not (low < node.val < high):
        return False
    return valid(node.left, low, node.val) and valid(node.right, node.val, high)
# valid(root, float("-inf"), float("inf"))

# 3. Walk two trees together (Same Tree)
def same(a, b):
    if a is None or b is None:
        return a is b
    return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)

# 4. BFS, one level per round
from collections import deque
queue = deque([root]) if root else deque()
while queue:
    level = []
    for _ in range(len(queue)):           # exactly the nodes of this level
        node = queue.popleft()
        level.append(node.val)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

# 5. Iterative inorder (sorted order in a BST); easy to stop early
stack, node = [], root
while stack or node:
    while node:
        stack.append(node)
        node = node.left
    node = stack.pop()
    ...                                   # visit node
    node = node.right

# 6. Return one thing, track another (paths that can turn at any node)
best = float("-inf")
def gain(node):
    nonlocal best
    if node is None:
        return 0
    left, right = max(gain(node.left), 0), max(gain(node.right), 0)
    best = max(best, node.val + left + right)   # uses both sides
    return node.val + max(left, right)          # the parent may use only one side

# 7. BST: walk a single path
node = root
while node:
    if target < node.val:
        node = node.left
    elif target > node.val:
        node = node.right
    else:
        break
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 25 | Invert Binary Tree | 226 | Easy | swap children at every node |
| 26 | Maximum Depth of Binary Tree | 104 | Easy | 1 + max of the children's depths |
| 27 | Same Tree | 100 | Easy | walk two trees in lockstep |
| 28 | Subtree of Another Tree | 572 | Easy | Same Tree check at every node |
| 29 | Lowest Common Ancestor of a BST | 235 | Medium | first node where p and q split |
| 30 | Binary Tree Level Order Traversal | 102 | Medium | BFS, one level per round |
| 31 | Validate Binary Search Tree | 98 | Medium | pass a (low, high) range down |
| 32 | Kth Smallest Element in a BST | 230 | Medium | inorder = sorted, stop at k |
| 33 | Construct Binary Tree from Preorder and Inorder Traversal | 105 | Medium | preorder gives the root, inorder splits left/right |
| 34 | Binary Tree Maximum Path Sum | 124 | Hard | return one-sided gain, track two-sided best |
| 35 | Serialize and Deserialize Binary Tree | 297 | Hard | preorder with markers for missing children |

## Python tools worth knowing cold

- `collections.deque` with `append` / `popleft` for BFS (never `list.pop(0)`)
- `nonlocal` to update an outer variable from a nested helper function
- `if node is None` for the base case; `a is b` to test "both are None" in one go
- `float("-inf")` / `float("inf")` or `None` as "no limit yet"
- tuple assignment `a.left, a.right = a.right, a.left` (the right side is evaluated first)
- Recursion depth: Python stops at 1,000 nested calls by default. The kit raises the limit to
  10,000 (as LeetCode does) and no test tree is deeper than 1,500, so recursion is safe here.
  In your own scripts use `sys.setrecursionlimit(10_000)` or an explicit stack.
