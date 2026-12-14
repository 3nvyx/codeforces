from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        missing = len(nums)              # the index range 0..n-1 lacks n, so start with it
        for i, x in enumerate(nums):
            missing ^= i ^ x             # every value that is present cancels its own index
        return missing
