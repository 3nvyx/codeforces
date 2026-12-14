from typing import Optional

from lckit import TreeNode


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node, low, high):
            """Every value in this subtree must lie strictly between low and high."""
            if node is None:
                return True
            if low is not None and node.val <= low:
                return False
            if high is not None and node.val >= high:
                return False
            # going left tightens the upper bound, going right tightens the lower bound
            return valid(node.left, low, node.val) and valid(node.right, node.val, high)

        return valid(root, None, None)    # None = no bound yet (safer than a sentinel number)
