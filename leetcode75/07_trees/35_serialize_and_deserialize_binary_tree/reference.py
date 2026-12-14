from typing import Optional

from lckit import TreeNode


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        """Preorder walk; every missing child is written as '#'."""
        parts = []

        def walk(node):
            if node is None:
                parts.append("#")
                return
            parts.append(str(node.val))
            walk(node.left)
            walk(node.right)

        walk(root)
        return ",".join(parts)            # e.g. "1,2,#,#,3,#,#"

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Read the tokens back in the same preorder."""
        tokens = iter(data.split(","))

        def build():
            token = next(tokens)
            if token == "#":
                return None
            node = TreeNode(int(token))
            node.left = build()           # same order as serialize: left, then right
            node.right = build()
            return node

        return build()
