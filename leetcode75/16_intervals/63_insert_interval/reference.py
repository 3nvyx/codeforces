from typing import List


class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        start, end = newInterval
        result = []
        i, n = 0, len(intervals)

        # 1. intervals that end before the new one starts: untouched
        while i < n and intervals[i][1] < start:
            result.append(intervals[i])
            i += 1

        # 2. intervals that overlap (or touch) the new one: fold them into it
        while i < n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1
        result.append([start, end])

        # 3. everything else starts after the merged interval ends: untouched
        result.extend(intervals[i:])
        return result
