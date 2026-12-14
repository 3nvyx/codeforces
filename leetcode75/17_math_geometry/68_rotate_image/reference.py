from typing import List


class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)

        # 1. transpose: swap across the main diagonal, (i, j) <-> (j, i)
        for i in range(n):
            for j in range(i + 1, n):          # j > i only, or every swap would be undone
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # 2. mirror each row left <-> right: (j, i) -> (j, n-1-i), the clockwise position
        for row in matrix:
            row.reverse()
