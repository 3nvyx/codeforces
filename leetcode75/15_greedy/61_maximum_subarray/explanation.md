# Explanation: 61. Maximum Subarray

## Intuition

Every subarray ends somewhere. So ask a smaller question at each index `j`: what is the best sum
of a subarray that ends *exactly* at `j`? Call it `cur`. There are only two kinds of subarray
ending at `j`:

- `nums[j]` on its own, or
- some subarray ending at `j - 1`, extended by `nums[j]`. The best of these uses the best
  subarray ending at `j - 1`, which is the previous `cur`.

So `cur = max(nums[j], cur + nums[j])`. In words: keep the running sum while it is positive, and
throw it away the moment it turns negative, because a negative prefix only drags down whatever
comes next. The answer is the largest `cur` over all positions. This is Kadane's algorithm.

Why the greedy "throw it away" step is safe: nothing is lost by dropping a negative prefix,
because any subarray that would have used it has a better version without it.

## Approach

1. Set `best = cur = nums[0]`.
2. For each later element `x`: `cur = max(x, cur + x)`, then `best = max(best, cur)`.
3. Return `best`.

## Walkthrough

`nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]`

| x  | cur = max(x, cur + x) | best |
|----|-----------------------|------|
| -2 | -2 (start)            | -2   |
| 1  | max(1, -1) = 1        | 1    |
| -3 | max(-3, -2) = -2      | 1    |
| 4  | max(4, 2) = 4         | 4    |
| -1 | max(-1, 3) = 3        | 4    |
| 2  | max(2, 5) = 5         | 5    |
| 1  | max(1, 6) = 6         | 6    |
| -5 | max(-5, 1) = 1        | 6    |
| 4  | max(4, 5) = 5         | 6    |

Answer: 6, from the run `[4, -1, 2, 1]`. Note that crossing the `-1` was worth it (the sum before
it was still positive), while the `-2` and `-3` at the start were dropped.

## Complexity

- **Time:** O(n). One pass, constant work per element.
- **Space:** O(1). Two numbers.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Every start and end, running sum | O(n²) | O(1) | Times out at 100,000 elements |
| Prefix sums minus the smallest earlier prefix | O(n) | O(1) | Same shape as Best Time to Buy and Sell Stock |
| Divide and conquer (left half, right half, crossing the middle) | O(n log n) | O(log n) | Sometimes asked as a follow-up |
| Kadane (this one) | O(n) | O(1) | The standard answer |

## Common mistakes

- Starting `best` (or `cur`) at `0`. For `[-3, -1, -2]` that returns 0, but the empty subarray is
  not allowed; the answer is -1.
- Returning `cur` instead of `best`. `cur` is only the best run ending at the *last* index.
- Confusing subarray with subsequence and adding up all the positive numbers. For `[2, -3, 2]`
  the answer is 2, not 4: the elements must be neighbours.
- Resetting whenever a negative *element* appears. The test is whether the running *sum* is
  negative; `[2, -1, 2]` should give 3.

## Pattern takeaway

**"Best contiguous run" → for each position, either extend the previous run or start fresh.**
It is a DP whose state is one number, which is why it reads as a greedy. The same extend-or-restart
step solves Maximum Product Subarray (track a min as well) and many "longest/best streak" problems.
