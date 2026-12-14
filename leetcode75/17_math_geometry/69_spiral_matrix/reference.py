from typing import List


class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        result = []
        top, bottom = 0, len(matrix) - 1          # rows not yet read: top..bottom
        left, right = 0, len(matrix[0]) - 1       # columns not yet read: left..right

        while top <= bottom and left <= right:
            for c in range(left, right + 1):      # top row, left to right
                result.append(matrix[top][c])
            top += 1
            for r in range(top, bottom + 1):      # right column, downwards
                result.append(matrix[r][right])
            right -= 1
            if top <= bottom:                     # is there still a separate bottom row?
                for c in range(right, left - 1, -1):
                    result.append(matrix[bottom][c])
                bottom -= 1
            if left <= right:                     # is there still a separate left column?
                for r in range(bottom, top - 1, -1):
                    result.append(matrix[r][left])
                left += 1
        return result
