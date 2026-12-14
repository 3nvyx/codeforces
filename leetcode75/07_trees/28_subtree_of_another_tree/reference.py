from typing import Optional

from lckit import TreeNode


class Solution:
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if subRoot is None:
            return True                   # (cannot happen under the constraints)
        if root is None:
            return False                  # nothing left to match against
        if self.same(root, subRoot):      # does the match start right here?
            return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

    def same(self, a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
        """Same Tree (problem 27): identical shape and values, all the way down."""
        if a is None or b is None:
            return a is b                 # True only when both are None
        return a.val == b.val and self.same(a.left, b.left) and self.same(a.right, b.right)
