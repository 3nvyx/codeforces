import pytest
from lckit import check, fresh, load

mod = load(__file__)

CASES = [
    # (coins, amount, expected)
    ([1, 2, 5], 11, 3),
    ([2], 3, -1),
    ([1], 0, 0),                            # amount 0 needs no coins
    ([1, 3, 4], 6, 2),                      # greedy "largest first" says 4 + 1 + 1 = 3
    ([5], 5, 1),
    ([2, 5, 10, 1], 27, 4),                 # unsorted denominations: 10 + 10 + 5 + 2
    ([9, 6, 5, 1], 11, 2),                  # 6 + 5; greedy says 9 + 1 + 1
    ([3, 7], 11, -1),                       # not a parity problem, still impossible
    ([7], 0, 0),                            # amount 0 even when no coin could ever fit
    ([2147483647], 2, -1),                  # a coin far bigger than the amount
    ([1, 2147483647], 2, 2),
    ([186, 419, 83, 408], 6249, 20),        # greedy with backtracking explores a huge tree
    ([1, 5, 10, 25], 1800, 72),             # 72 quarters
    # Near the limits. Plain recursion over "which coin next" is exponential in amount / coin.
    ([411, 412, 413, 414, 415, 416, 417, 418, 419, 420, 421, 422], 9864, 24),
    ([6, 10, 14], 9999, -1),                # all coins even, odd amount
]


@pytest.mark.parametrize("coins, amount, expected", CASES)
def test_coin_change(coins, amount, expected):
    got = mod.Solution().coinChange(fresh(coins), amount)
    check(got, expected, coins=coins, amount=amount)
