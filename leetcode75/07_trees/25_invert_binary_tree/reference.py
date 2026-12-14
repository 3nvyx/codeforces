from typing import Optional

from lckit import TreeNode


class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None
        # Invert both subtrees, then hang each one on the opposite side.
        # The tuple assignment evaluates both calls before either child is overwritten.
        root.left, root.right = self.invertTree(root.right), self.invertTree(root.left)
        return root
