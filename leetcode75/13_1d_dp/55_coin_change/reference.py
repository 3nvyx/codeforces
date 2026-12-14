from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        unreachable = amount + 1                 # more coins than any real answer can need
        # fewest[a] = fewest coins that sum to exactly a
        fewest = [0] + [unreachable] * amount
        for a in range(1, amount + 1):
            for coin in coins:
                # Use `coin` as the last coin; the rest must make a - coin.
                if coin <= a and fewest[a - coin] + 1 < fewest[a]:
                    fewest[a] = fewest[a - coin] + 1
        return fewest[amount] if fewest[amount] != unreachable else -1
