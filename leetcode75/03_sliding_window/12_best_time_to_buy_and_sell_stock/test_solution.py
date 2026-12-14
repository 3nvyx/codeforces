import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)


def _by_best_later_price(prices):
    """Independent answer: scan right to left, pairing each buy day with the highest later price."""
    best = 0
    highest_later = 0
    for price in reversed(prices):
        best = max(best, highest_later - price)
        highest_later = max(highest_later, price)
    return best


_rng = random.Random(121)
N = 100_000

# 10 falling runs 10000, 9999, ..., 1. The only way to profit is to buy the 1 that ends a run
# and sell the 10000 that starts the next: 9999. Trying every pair is ~5 billion comparisons.
BIG_SAWTOOTH = list(range(10_000, 0, -1)) * 10
# Never rises (each price repeated 10 times, then one lower): no profitable trade at all.
BIG_FALLING = [10_000 - i // 10 for i in range(N)]
# Random, with the highest price early and the lowest price late: max - min is NOT the answer.
BIG_TRAP = [_rng.randint(2_000, 8_000) for _ in range(N)]
BIG_TRAP[10] = 10_000
BIG_TRAP[-10] = 0

CASES = [
    # (prices, expected)
    ([7, 1, 5, 3, 6, 4], 5),
    ([7, 6, 4, 3, 1], 0),
    ([2, 4, 1], 2),                    # global minimum comes after the best sale
    ([5], 0),                          # one day: no trade possible
    ([1, 2], 1),
    ([2, 1], 0),
    ([3, 3, 3, 3], 0),
    ([3, 2, 6, 5, 0, 3], 4),           # max(prices) - min(prices) would say 6
    ([0, 10_000], 10_000),
    ([10_000, 0], 0),
    ([1, 2, 3, 4, 5], 4),
    ([2, 1, 2, 1, 0, 1, 2], 2),
    (BIG_SAWTOOTH, 9_999),
    (BIG_FALLING, 0),
    (BIG_TRAP, _by_best_later_price(BIG_TRAP)),
]


@pytest.mark.parametrize("prices, expected", CASES)
def test_best_time_to_buy_and_sell_stock(prices, expected):
    got = mod.Solution().maxProfit(fresh(prices))
    check(got, expected, prices=prices)
