# 55. Coin Change

**LeetCode 322** · Medium · 1-D Dynamic Programming

## Problem

You have coins of several denominations, listed in `coins`, and an unlimited supply of each.
Given a target `amount`, return the **smallest number of coins** whose values add up to exactly
`amount`.

- If no combination of coins adds up to `amount`, return `-1`.
- If `amount` is `0`, the answer is `0` (use no coins).

The denominations are in no particular order.

## Examples

```
Input:  coins = [1, 2, 5], amount = 11
Output: 3             # 5 + 5 + 1
```

```
Input:  coins = [2], amount = 3
Output: -1            # only even totals are possible
```

```
Input:  coins = [1], amount = 0
Output: 0
```

```
Input:  coins = [1, 3, 4], amount = 6
Output: 2             # 3 + 3. Grabbing the biggest coin first gives 4 + 1 + 1 = 3 coins
```

## Constraints

- `1 <= len(coins) <= 12`
- `1 <= coins[i] <= 2_147_483_647` (a coin can be far larger than any amount)
- `0 <= amount <= 10_000`

## Your task

Fill in `Solution.coinChange` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 55
```

Stuck? Go in this order: `./lc hint 55` → `explanation.md` → `reference.py`.
