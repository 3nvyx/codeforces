from typing import List


class Solution:
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        intervals = sorted(intervals)                      # by start time
        for i in range(1, len(intervals)):
            # the next meeting starts before the previous one has ended
            if intervals[i][0] < intervals[i - 1][1]:
                return False
        return True
