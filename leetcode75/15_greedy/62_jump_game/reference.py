from typing import List


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0                           # farthest index reachable so far
        for i, jump in enumerate(nums):
            if i > farthest:                   # index i lies beyond everything reachable
                return False
            farthest = max(farthest, i + jump)
        return True                            # the loop stood on every index, including the last
