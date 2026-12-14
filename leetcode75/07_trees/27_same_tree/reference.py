from typing import Optional

from lckit import TreeNode


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is None:
            return True                   # both ran out at the same place
        if p is None or q is None:
            return False                  # one has a node where the other has a gap
        if p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
