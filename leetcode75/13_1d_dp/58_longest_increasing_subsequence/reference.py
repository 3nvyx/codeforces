from bisect import bisect_left
from typing import List


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # tails[k] = smallest value that can end an increasing subsequence of length k + 1.
        # tails is always sorted, so the right slot for x is found by binary search.
        tails = []
        for x in nums:
            i = bisect_left(tails, x)        # first tail that is >= x
            if i == len(tails):
                tails.append(x)              # x extends the longest subsequence found so far
            else:
                tails[i] = x                 # same length, smaller ending: easier to extend later
        return len(tails)

    def lengthOfLIS_quadratic(self, nums: List[int]) -> int:
        """The classic O(n^2) DP. Slower, but it is the version to understand first."""
        # longest[i] = length of the longest increasing subsequence that ENDS at nums[i]
        longest = [1] * len(nums)
        for i in range(len(nums)):
            for j in range(i):
                if nums[j] < nums[i] and longest[j] + 1 > longest[i]:
                    longest[i] = longest[j] + 1
        return max(longest)
