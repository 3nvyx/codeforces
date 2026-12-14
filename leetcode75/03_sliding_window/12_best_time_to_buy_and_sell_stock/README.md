# 12. Best Time to Buy and Sell Stock

**LeetCode 121** · Easy · Sliding Window

## Problem

`prices[i]` is the price of a stock on day `i`. You may make one trade: buy one share on some
day and sell it on a *later* day. Return the largest profit (selling price minus buying price)
you can make. If no trade makes money, including when there is only one day, return `0`.

You cannot sell before you buy, so the cheapest day only helps if a higher price comes after it.

## Examples

```
Input:  prices = [7, 1, 5, 3, 6, 4]
Output: 5             # buy at 1 (day 1), sell at 6 (day 4)
```

```
Input:  prices = [7, 6, 4, 3, 1]
Output: 0             # the price only falls: do not trade
```

```
Input:  prices = [2, 4, 1]
Output: 2             # buy at 2, sell at 4. The lowest price (1) comes too late to use.
```

## Constraints

- `1 <= len(prices) <= 100_000`
- `0 <= prices[i] <= 10_000`

## Your task

Fill in `Solution.maxProfit` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 12
```

Stuck? Go in this order: `./lc hint 12` → `explanation.md` → `reference.py`.
