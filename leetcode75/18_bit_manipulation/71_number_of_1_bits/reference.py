class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n:
            n &= n - 1        # clears the lowest 1 bit
            count += 1        # so the loop runs once per 1 bit
        return count
