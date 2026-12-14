from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # largest / smallest product of a subarray that ENDS at the current element
        largest = smallest = best = nums[0]
        for x in nums[1:]:
            if x < 0:
                # A negative factor flips the order: the smallest product becomes the largest.
                largest, smallest = smallest, largest
            largest = max(x, largest * x)        # extend the previous subarray or start fresh at x
            smallest = min(x, smallest * x)
            best = max(best, largest)
        return best
