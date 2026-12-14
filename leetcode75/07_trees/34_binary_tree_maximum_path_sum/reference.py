from typing import Optional

from lckit import TreeNode


class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = root.val                   # not 0: every value may be negative

        def gain(node):
            """Best sum of a path that starts at `node` and only goes down."""
            nonlocal best
            if node is None:
                return 0
            left = max(gain(node.left), 0)     # a negative branch is simply not taken
            right = max(gain(node.right), 0)
            # path that bends at this node: may use both branches
            best = max(best, node.val + left + right)
            # a path continuing to the parent can keep only one branch
            return node.val + max(left, right)

        gain(root)
        return best
