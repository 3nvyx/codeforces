from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            area = (right - left) * min(height[left], height[right])
            if area > best:
                best = area
            # The shorter line limits this container. Any other container using it is
            # narrower and no taller, so that line is finished: move past it.
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best
