from collections import Counter
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)                          # value -> frequency

        # Bucket sort: buckets[f] holds every value that appears exactly f times.
        # A frequency can never exceed len(nums), so the bucket list has a fixed size.
        buckets = [[] for _ in range(len(nums) + 1)]
        for value, freq in count.items():
            buckets[freq].append(value)

        result = []
        for freq in range(len(buckets) - 1, 0, -1):    # most frequent first
            for value in buckets[freq]:
                result.append(value)
                if len(result) == k:
                    return result
        return result
