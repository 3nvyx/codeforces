from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        kept = 0
        last_end = float("-inf")                               # end of the last interval we kept
        for start, end in sorted(intervals, key=lambda iv: iv[1]):   # earliest finish first
            if start >= last_end:                              # touching is allowed
                kept += 1
                last_end = end
        return len(intervals) - kept                           # everything not kept is removed
