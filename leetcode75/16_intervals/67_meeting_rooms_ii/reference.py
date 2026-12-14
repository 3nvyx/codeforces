from typing import List


class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        starts = sorted(start for start, _ in intervals)
        ends = sorted(end for _, end in intervals)

        in_progress = busiest = 0
        j = 0                              # ends[j] = earliest end not yet processed
        for start in starts:
            # Meetings that ended at or before this start have freed their rooms. The loop
            # cannot run off the list: this meeting's own end is in `ends` and is > start.
            while ends[j] <= start:
                in_progress -= 1
                j += 1
            in_progress += 1
            busiest = max(busiest, in_progress)
        return busiest
