# Explanation: 51. House Robber II

## Intuition

A circle has no "first" house to start a left-to-right DP from. But the circle differs from the
row in exactly one constraint: houses `0` and `n - 1` are neighbours. Any valid plan therefore
falls into at least one of two groups:

- plans that do **not** use the last house: these are exactly the valid plans for the row
  `nums[0 .. n-2]`;
- plans that do **not** use the first house: exactly the valid plans for the row
  `nums[1 .. n-1]`.

(Plans that use neither are in both groups, which is harmless when taking a maximum.) Inside
each range no pair is adjacent "around the corner" any more, so the ordinary row solution
applies. The best circular plan is the better of the two row answers.

## Approach

1. If there is one house, return its value.
2. `rob_row(houses)`: the two-variable DP from problem 50,
   `previous, best = best, max(best, previous + money)`.
3. Return `max(rob_row(nums[:-1]), rob_row(nums[1:]))`.

## Walkthrough

`nums = [2, 1, 1, 2]`

- Without the last house: `[2, 1, 1]` → best row plan is `2 + 1 = 3` (houses 0 and 2).
- Without the first house: `[1, 1, 2]` → best row plan is `1 + 2 = 3` (houses 1 and 3).
- Answer: `max(3, 3) = 3`.

The row answer for the full list would be 4 (houses 0 and 3), which is illegal in a circle. No
range contains both of them, so that plan is never considered.

`rob_row([2, 1, 1])` in detail:

| money | previous (before) | best (before) | new best |
|-------|-------------------|---------------|----------|
| 2 | 0 | 0 | 2 |
| 1 | 0 | 2 | 2 |
| 1 | 2 | 2 | 3 |

## Complexity

- **Time:** O(n). Two linear passes.
- **Space:** O(n) for the two slices, O(1) if you pass index ranges instead of slicing.

## Other approaches

Carry an extra flag through one DP ("did I rob house 0?") and forbid the last house when the
flag is set. It works but is more code and easier to get wrong than two calls to a helper you
already trust.

## Common mistakes

- Forgetting the single-house case. `nums[:-1]` and `nums[1:]` are both empty for `[5]`, and the
  result would be 0.
- Running the row DP on the whole list and then "fixing" the answer by subtracting the smaller
  of the first and last house. The optimal circular plan can be completely different from the
  optimal row plan.
- Excluding both ends at once (`nums[1:-1]`). That throws away plans that use one of them.
- Thinking the two cases must be "rob the first" and "rob the last". The useful split is about
  which house is **excluded**; the helper is still free to skip the other end as well.

## Pattern takeaway

**Break a circular constraint by case analysis on the one place where the circle closes.** Fix
(or exclude) an element there, and each case becomes a linear problem you already know how to
solve. The same move handles circular arrays in general, for example "maximum sum circular
subarray".
