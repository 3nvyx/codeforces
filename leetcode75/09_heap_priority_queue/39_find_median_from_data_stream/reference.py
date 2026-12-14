import heapq


class MedianFinder:
    def __init__(self):
        self.small = []   # max-heap of the smaller half (stored negated: heapq is a min-heap)
        self.large = []   # min-heap of the larger half
        # invariant: len(small) == len(large) or len(small) == len(large) + 1

    def addNum(self, num: int) -> None:
        # Route the number through `small` so the largest of the small half moves up;
        # this keeps every value in `small` <= every value in `large`.
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small):         # restore the size invariant
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])              # odd count: the middle value
        return (-self.small[0] + self.large[0]) / 2   # even count: mean of the two middle values
