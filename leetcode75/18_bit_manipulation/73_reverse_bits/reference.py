class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        for _ in range(32):                       # always 32 steps, even after n hits 0
            result = (result << 1) | (n & 1)      # make room, then copy n's lowest bit in
            n >>= 1                               # move on to n's next bit
        return result
