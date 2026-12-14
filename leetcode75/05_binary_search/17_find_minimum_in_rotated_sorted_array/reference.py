from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        lo, hi = 0, len(nums) - 1           # the minimum is always inside nums[lo..hi]
        while lo < hi:
            mid = (lo + hi) // 2
            if nums[mid] > nums[hi]:
                lo = mid + 1                # mid is in the big run: the drop is to its right
            else:
                hi = mid                    # mid..hi is ascending: minimum is mid or left of it
        return nums[lo]
