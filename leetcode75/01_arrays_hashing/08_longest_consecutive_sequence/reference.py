from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        values = set(nums)
        best = 0

        for x in values:                 # iterate the SET, so duplicates are visited once
            if x - 1 in values:
                continue                 # x is in the middle of a run; its start will handle it

            # x is the smallest number of its run: count upwards from here.
            length = 1
            while x + length in values:
                length += 1
            best = max(best, length)

        return best
