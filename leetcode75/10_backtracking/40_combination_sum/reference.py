from typing import List


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates = sorted(candidates)   # sorted, so we can stop as soon as a number is too big
        result = []
        path = []

        def backtrack(start, remaining):
            if remaining == 0:
                result.append(path[:])    # copy: `path` keeps changing
                return
            for i in range(start, len(candidates)):
                value = candidates[i]
                if value > remaining:
                    break                 # every later candidate is even larger
                path.append(value)
                backtrack(i, remaining - value)   # i, not i + 1: the same number may be reused
                path.pop()

        backtrack(0, target)
        return result
