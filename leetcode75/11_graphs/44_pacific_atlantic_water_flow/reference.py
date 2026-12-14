from typing import List


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])

        def climb(starts):
            """Every cell that can drain to the ocean touching the `starts` cells.

            Walk backwards from the shore: step to a neighbour only if it is at least as
            high, because water would flow from that neighbour down to the current cell.
            """
            reached = set(starts)
            stack = list(starts)
            while stack:
                r, c = stack.pop()
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if (
                        0 <= nr < rows and 0 <= nc < cols
                        and (nr, nc) not in reached
                        and heights[nr][nc] >= heights[r][c]
                    ):
                        reached.add((nr, nc))
                        stack.append((nr, nc))
            return reached

        pacific_shore = [(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)]
        atlantic_shore = [(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)]

        both = climb(pacific_shore) & climb(atlantic_shore)
        return [[r, c] for r, c in sorted(both)]
