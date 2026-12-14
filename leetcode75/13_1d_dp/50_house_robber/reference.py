from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        # best     = most money from the houses seen so far
        # previous = most money from the houses seen so far, excluding the latest one
        previous, best = 0, 0
        for money in nums:
            # Skip this house (keep best) or rob it (previous + money).
            previous, best = best, max(best, previous + money)
        return best
