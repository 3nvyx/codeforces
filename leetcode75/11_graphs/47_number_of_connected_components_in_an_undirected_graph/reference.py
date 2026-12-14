from typing import List


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))      # every node starts as the root of its own set
        size = [1] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]    # path halving keeps the trees flat
                x = parent[x]
            return x

        components = n
        for a, b in edges:
            root_a, root_b = find(a), find(b)
            if root_a == root_b:
                continue                         # already connected: nothing merges
            if size[root_a] < size[root_b]:      # hang the smaller tree under the larger
                root_a, root_b = root_b, root_a
            parent[root_b] = root_a
            size[root_a] += size[root_b]
            components -= 1                      # two components became one
        return components
