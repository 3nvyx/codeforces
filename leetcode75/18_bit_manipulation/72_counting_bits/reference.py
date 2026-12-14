from typing import List


class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = [0] * (n + 1)
        for i in range(1, n + 1):
            # i >> 1 is i without its last bit (already computed, since it is smaller);
            # i & 1 is that last bit.
            ans[i] = ans[i >> 1] + (i & 1)
        return ans
