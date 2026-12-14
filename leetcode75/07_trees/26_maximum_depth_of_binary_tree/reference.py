from typing import Optional

from lckit import TreeNode


class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0          # an empty tree has no levels
        # this node is one level, plus the deeper of its two subtrees
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
