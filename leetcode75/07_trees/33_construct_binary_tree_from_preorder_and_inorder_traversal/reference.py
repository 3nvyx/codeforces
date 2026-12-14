from typing import List, Optional

from lckit import TreeNode


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        position = {value: i for i, value in enumerate(inorder)}   # value -> index in inorder
        next_root = iter(preorder)        # preorder hands out roots in the order we build them

        def build(lo, hi):
            """Build the subtree whose nodes are inorder[lo..hi]."""
            if lo > hi:
                return None
            root = TreeNode(next(next_root))
            mid = position[root.val]
            root.left = build(lo, mid - 1)     # left first: preorder lists the left subtree first
            root.right = build(mid + 1, hi)
            return root

        return build(0, len(inorder) - 1)
