from lckit import TreeNode


class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        lo, hi = min(p.val, q.val), max(p.val, q.val)
        node = root
        while node:
            if hi < node.val:
                node = node.left          # both targets are smaller: go left
            elif lo > node.val:
                node = node.right         # both targets are larger: go right
            else:
                return node               # lo <= node.val <= hi: the paths split here
