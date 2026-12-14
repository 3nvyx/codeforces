# Explanation: 56. Maximum Product Subarray

## Intuition

The sum version of this problem (Kadane's algorithm) keeps the best sum of a subarray ending at
the current position and either extends it or starts over. Products break that idea in one way:
multiplying by a negative number turns the largest value into the smallest and the smallest into
the largest. A product that looks hopeless (very negative) can become the winner at the next
negative element.

So keep both extremes for subarrays that **end at the current element**:

- `largest`: the maximum product,
- `smallest`: the minimum product.

A subarray ending at `x` is either `x` alone or a subarray ending at the previous element times
`x`. Multiplying a set of numbers by `x` sends its maximum and minimum to the two ends again
(swapped when `x < 0`), so the new extremes can only come from `x`, `largest * x` and
`smallest * x`. No other earlier product can matter.

## Approach

1. `largest = smallest = best = nums[0]`.
2. For each further `x`:
   - if `x < 0`, swap `largest` and `smallest` (after the multiplication their roles flip);
   - `largest = max(x, largest * x)`;
   - `smallest = min(x, smallest * x)`;
   - `best = max(best, largest)`.
3. Return `best`.

The swap is a tidy way to write "max and min of the three candidates". Without it:
`largest, smallest = max(x, largest*x, smallest*x), min(x, largest*x, smallest*x)` as one tuple
assignment.

Zeros: when `x == 0` both values become 0. At the next element, `max(x, 0 * x)` picks `x`
itself, which is exactly "start a new subarray after the zero".

## Walkthrough

`nums = [2, -5, -2, -4, 3]`

| x | swap? | largest | smallest | best |
|---|-------|---------|----------|------|
| 2 | start | 2 | 2 | 2 |
| -5 | yes → (2, 2) | max(-5, 2·-5) = -5 | min(-5, 2·-5) = -10 | 2 |
| -2 | yes → (-10, -5) | max(-2, -10·-2) = 20 | min(-2, -5·-2) = -2 | 20 |
| -4 | yes → (-2, 20) | max(-4, -2·-4) = 8 | min(-4, 20·-4) = -80 | 20 |
| 3 | no | max(3, 8·3) = 24 | min(3, -80·3) = -240 | 24 |

Answer: 24, the subarray `[-2, -4, 3]`. With three negatives the best subarray has to leave one
out, and the running minimum is what lets the algorithm recover after each sign flip.

## Complexity

- **Time:** O(n). A constant number of multiplications per element.
- **Space:** O(1). (The reference slices `nums[1:]` for readability, which copies the list; loop
  over indices to avoid even that.)

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Every subarray with a running product | O(n²) | O(1) | 2·10⁸ multiplications for n = 20,000: too slow (the large tests have a 1-second limit) |
| Track max and min (this one) | O(n) | O(1) | |
| Prefix and suffix products | O(n) | O(1) | Within a zero-free block the best subarray is a prefix or a suffix of the block: scan left-to-right and right-to-left, resetting the running product to 1 after a zero |

## Common mistakes

- Tracking only the maximum, as in Kadane's algorithm for sums. `[-2, 3, -4]` → 3 instead of 24.
- Updating `largest` first and then using the **new** `largest` to compute `smallest`. Use tuple
  assignment or the swap.
- Initialising `best` to 0. For `[-2]` the answer is -2.
- Resetting the running values to 0 instead of letting the "`x` alone" candidate restart them,
  or forgetting that 0 itself can be the answer (`[-2, 0, -1]`).
- Multiplying non-adjacent elements. The subarray must be contiguous.

## Pattern takeaway

**"Best subarray ending here" DP, with enough state to survive the operation.** For sums one
value is enough. When the operation can flip the order (multiplying by negatives), carry the
maximum and the minimum together. Ask of any running-state DP: what do I need to know about the
past so that one new element lets me update it?
