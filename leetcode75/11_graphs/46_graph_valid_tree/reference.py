from typing import List


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # A tree on n nodes has exactly n - 1 edges. With that many edges,
        # "connected" and "no cycle" are equivalent, so one of them is enough to check.
        if len(edges) != n - 1:
            return False

        neighbors = [[] for _ in range(n)]
        for a, b in edges:
            neighbors[a].append(b)
            neighbors[b].append(a)

        # Connectivity: can we reach all n nodes from node 0?
        seen = {0}
        stack = [0]
        while stack:
            node = stack.pop()
            for nxt in neighbors[node]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        return len(seen) == n
