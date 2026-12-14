from collections import deque
from typing import Optional

from lckit import Node

# class Node:
#     def __init__(self, val=0, neighbors=None):
#         self.val = val
#         self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:
        if node is None:
            return None

        # original node -> its copy. Doubles as the "visited" set.
        copies = {node: Node(node.val)}
        queue = deque([node])
        while queue:
            current = queue.popleft()
            for neighbor in current.neighbors:
                if neighbor not in copies:              # first time we see it: create its copy
                    copies[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)
                # Wire the edge between the two *copies*, never to an original node.
                copies[current].neighbors.append(copies[neighbor])
        return copies[node]
