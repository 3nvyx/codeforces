from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_of = {}                      # value -> index where we saw it
        for i, x in enumerate(nums):
            need = target - x              # the partner that would complete the pair
            if need in index_of:
                return [index_of[need], i]
            index_of[x] = i                # store AFTER the check, so x never pairs with itself
        return []                          # unreachable: the problem guarantees an answer
