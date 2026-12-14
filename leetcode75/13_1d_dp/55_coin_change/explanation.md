# Explanation: 55. Coin Change

## Intuition

Greedy does not work for arbitrary denominations, so every coin must be tried. The trick is to
try them in a way that reuses work.

Take any optimal way to pay amount `a` and remove one coin of value `c` from it. What is left
pays `a - c`, and it must itself be optimal for `a - c` (otherwise swap in a better one and
improve the whole thing). So an optimal answer for `a` is "one coin `c`, plus an optimal answer
for `a - c`", for the best choice of `c`:

```
fewest(0) = 0
fewest(a) = 1 + min(fewest(a - c) for c in coins if c <= a)
```

If no coin leads to a reachable amount, `a` is unreachable.

## Approach

1. `fewest = [0] + [amount + 1] * amount`. The value `amount + 1` plays the role of infinity:
   the worst real answer is `amount` coins of value 1.
2. For `a` from 1 to `amount`, for each `coin <= a`:
   `fewest[a] = min(fewest[a], fewest[a - coin] + 1)`.
3. Return `fewest[amount]`, or `-1` if it is still `amount + 1`.

Amounts are processed in increasing order, so `fewest[a - coin]` is always final when it is
read. An unreachable `fewest[a - coin]` is `amount + 1`; adding 1 keeps it above every real
answer, so it never wins a `min` against a reachable option and no special case is needed.

## Walkthrough

`coins = [1, 3, 4]`, `amount = 6` (infinity shown as ∞)

| a | via coin 1 | via coin 3 | via coin 4 | fewest[a] |
|---|-----------|-----------|-----------|-----------|
| 0 | | | | 0 |
| 1 | fewest[0]+1 = 1 | | | 1 |
| 2 | fewest[1]+1 = 2 | | | 2 |
| 3 | fewest[2]+1 = 3 | fewest[0]+1 = 1 | | 1 |
| 4 | fewest[3]+1 = 2 | fewest[1]+1 = 2 | fewest[0]+1 = 1 | 1 |
| 5 | fewest[4]+1 = 2 | fewest[2]+1 = 3 | fewest[1]+1 = 2 | 2 |
| 6 | fewest[5]+1 = 3 | fewest[3]+1 = 2 | fewest[2]+1 = 3 | 2 |

Answer: 2 (`3 + 3`). The greedy route `4 + 1 + 1` shows up as the 3 in the last column of the
last row and loses the `min`.

## Complexity

- **Time:** O(amount × len(coins)). At most 10,000 × 12 = 120,000 steps.
- **Space:** O(amount) for the table.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Greedy, largest coin first | O(n log n) | O(1) | Wrong in general (`[1, 3, 4]`, 6) |
| Plain recursion over the next coin | exponential | O(amount) | Times out on the large tests |
| Recursion + memo on the remaining amount | O(amount × coins) | O(amount) | Same recurrence top-down. Recursion depth can reach `amount / smallest coin`: with a coin of 1 and amount 10,000 that is 10,000 frames, beyond Python's default limit |
| BFS over amounts (each coin is an edge, answer = number of levels) | O(amount × coins) | O(amount) | Needs a visited set, or it is exponential again |

## Common mistakes

- Greedy. It happens to work for real-world currencies, which is why it feels right.
- Using `float("inf")` and forgetting to convert it to `-1`, or returning it for amount 0.
- Initialising the table with 0 or -1 and then taking `min`, which lets "impossible" win.
- Mishandling `amount = 0`: the answer is 0, not -1.
- Allocating a table sized by the largest coin. Coins can be as large as 2³¹ − 1; only `amount`
  matters.
- Looping coins on the outside and amounts on the inside works too for this problem (order does
  not matter when minimising), but do not copy that habit blindly into counting problems, where
  the loop order decides whether you count combinations or permutations.

## Pattern takeaway

**Unbounded knapsack, minimising:** `dp[a] = min(dp[a - item] + 1)` over all items, with an
"infinity" start value and `dp[0] = 0`. Whenever a greedy choice can be beaten by a combination
of smaller choices, tabulate over the target value instead. Word Break (problem 57) has the same
skeleton with `or` in place of `min`.
