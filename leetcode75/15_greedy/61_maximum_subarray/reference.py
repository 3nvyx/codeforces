from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        best = cur = nums[0]           # cur = best sum of a subarray ending at the current index
        for x in nums[1:]:
            cur = max(x, cur + x)      # extend the previous run, or start fresh at x
            best = max(best, cur)
        return best
