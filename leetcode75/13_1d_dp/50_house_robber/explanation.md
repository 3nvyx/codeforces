# Explanation: 50. House Robber

## Intuition

Greedy patterns fail (all even positions, all odd positions, always the richest house first),
because a choice here limits the choices next door. What does work is asking one small question
per house: **rob it or skip it?**

Let `best(i)` be the maximum loot from houses `0..i`.

- Skip house `i`: the answer is whatever was best for houses `0..i-1`, that is `best(i - 1)`.
- Rob house `i`: house `i - 1` cannot be used, so add `nums[i]` to the best for houses
  `0..i-2`, that is `best(i - 2) + nums[i]`.

```
best(i) = max(best(i - 1), best(i - 2) + nums[i])
```

`best(i)` is defined as the optimum for a prefix whether or not its last house is used, which is
why "skip two in a row" is covered automatically: `best(i - 2)` may itself have skipped house
`i - 2`.

## Approach

The recurrence only looks back two positions, so two variables replace the table:

1. `previous = 0` (best up to two houses back), `best = 0` (best up to the last house).
2. For each `money` in `nums`: `previous, best = best, max(best, previous + money)`.
3. Return `best`.

Starting both at 0 means "no houses, no money" and removes any special case for lists of length
1 or 2.

## Walkthrough

`nums = [2, 7, 9, 3, 1]`

| House | money | previous (before) | best (before) | max(best, previous + money) |
|-------|-------|-------------------|---------------|------------------------------|
| 0 | 2 | 0 | 0 | max(0, 2) = 2 |
| 1 | 7 | 0 | 2 | max(2, 7) = 7 |
| 2 | 9 | 2 | 7 | max(7, 11) = 11 |
| 3 | 3 | 7 | 11 | max(11, 10) = 11 |
| 4 | 1 | 11 | 11 | max(11, 12) = 12 |

Answer: 12 (houses 0, 2, 4).

## Complexity

- **Time:** O(n). One `max` per house.
- **Space:** O(1).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Try every valid subset / plain recursion | O(1.618ⁿ) | O(n) | Times out long before 100 houses |
| Recursion + memo on the index | O(n) | O(n) | Top-down version of the same recurrence |
| Table `dp[i]` | O(n) | O(n) | Easier to debug; then shrink to two variables |

## Common mistakes

- Comparing "sum of even indices" with "sum of odd indices". `[2, 1, 1, 2]` → 4, not 3.
- Writing the recurrence as `dp[i] = dp[i - 2] + nums[i]` (forcing house `i` to be robbed).
  Without the `max` with `dp[i - 1]`, later houses cannot build on a better earlier total.
- Index errors on short inputs (`dp[1]` when there is one house). The two-variable form avoids
  them.
- Updating the two variables one at a time in the wrong order. Use tuple assignment, or a
  temporary variable.

## Pattern takeaway

**Take-or-skip DP:** `best(i) = max(skip i, take i + best of what stays compatible)`. The same
shape appears in House Robber II (51), in "delete and earn", and in weighted interval
scheduling. When the recurrence reads only the last two states, two variables are enough.
