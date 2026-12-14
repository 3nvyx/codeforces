from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:           # the two slices below would both be empty
            return nums[0]

        def rob_row(houses: List[int]) -> int:
            """House Robber I: houses in a straight line."""
            previous, best = 0, 0
            for money in houses:
                previous, best = best, max(best, previous + money)
            return best

        # The first and last house can never both be robbed, so at least one of them is
        # left alone. Drop the last house, or drop the first: each leftover is a plain row.
        return max(rob_row(nums[:-1]), rob_row(nums[1:]))
