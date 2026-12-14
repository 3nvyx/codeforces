from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        merged = []
        for start, end in sorted(intervals):              # by start
            if merged and start <= merged[-1][1]:         # overlaps (or touches) the last block
                merged[-1][1] = max(merged[-1][1], end)   # max: the new one may be swallowed
            else:
                merged.append([start, end])               # a gap: start a new block
        return merged
