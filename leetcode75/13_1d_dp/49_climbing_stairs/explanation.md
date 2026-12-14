# Explanation: 49. Climbing Stairs

## Intuition

Split all the ways to reach step `n` by their final move:

- the final move was a 1-step: before it you stood on step `n - 1`, and there are `ways(n - 1)`
  ways to have got there;
- the final move was a 2-step: before it you stood on step `n - 2`, `ways(n - 2)` ways.

The two groups do not overlap (the last move is one or the other) and together cover everything,
so

```
ways(n) = ways(n - 1) + ways(n - 2)
```

with `ways(0) = 1` (one way to be at the bottom: do nothing) and `ways(1) = 1`. This is the
Fibonacci sequence.

## Approach

Recursing on the formula directly recomputes the same values over and over: `ways(43)` is
needed by both `ways(45)` and `ways(44)`, `ways(42)` by three callers, and so on. The call tree
has about `ways(n)` leaves, roughly 1.8 billion for `n = 45`.

Compute each value once instead, from small to large:

1. `prev, curr = 1, 1` which stand for `ways(0)` and `ways(1)`.
2. Repeat `n - 1` times: `prev, curr = curr, prev + curr`.
3. Return `curr`.

## Walkthrough

`n = 5`

| After iteration | prev | curr | curr is |
|-----------------|------|------|---------|
| start | 1 | 1 | ways(1) |
| 1 | 1 | 2 | ways(2) |
| 2 | 2 | 3 | ways(3) |
| 3 | 3 | 5 | ways(4) |
| 4 | 5 | 8 | ways(5) |

Answer: 8.

## Complexity

- **Time:** O(n). One addition per step.
- **Space:** O(1). Two variables.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Plain recursion | O(1.618ⁿ) | O(n) | Times out well before n = 40 |
| Recursion + memo (`@functools.cache` or a dict) | O(n) | O(n) | Top-down DP; same recurrence |
| Table `dp[0..n]` | O(n) | O(n) | Bottom-up DP |
| Two variables (this one) | O(n) | O(1) | The table only ever reads its last two cells |

## Common mistakes

- Plain recursion without memoization. Correct, but exponential.
- Wrong base cases, e.g. starting from `ways(1) = 1, ways(2) = 1`, which shifts every answer by
  one position.
- Off-by-one in the loop count. Check `n = 1` and `n = 2` by hand.
- Treating `1 + 2` and `2 + 1` as the same. Order matters here.

## Pattern takeaway

**The DP recipe in its smallest form:** (1) define the subproblem (`ways(k)` = number of ways to
reach step `k`), (2) write the recurrence by asking "what was the last decision?", (3) fix the
base cases, (4) fill in order, (5) keep only the cells the recurrence still needs. Every problem
in this group follows the same five steps.
