from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for x in nums:
            if x in seen:      # O(1) average lookup
                return True
            seen.add(x)
        return False
