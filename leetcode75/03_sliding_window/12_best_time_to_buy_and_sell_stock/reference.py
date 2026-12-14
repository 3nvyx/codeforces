from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowest = prices[0]          # cheapest price so far = best day to have bought
        best = 0                    # doing nothing is always allowed
        for price in prices:
            if price < lowest:
                lowest = price
            elif price - lowest > best:
                best = price - lowest       # profit from selling today
        return best
