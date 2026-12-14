from typing import Optional

from lckit import TreeNode


class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Iterative inorder traversal: nodes come off the stack in ascending order.
        stack = []
        node = root
        while stack or node:
            while node:                   # go as far left as possible
                stack.append(node)
                node = node.left
            node = stack.pop()            # next smallest value
            k -= 1
            if k == 0:
                return node.val           # stop early: no need to visit the rest
            node = node.right
