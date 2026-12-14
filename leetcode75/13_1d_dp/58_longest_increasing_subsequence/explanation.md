# Explanation: 58. Longest Increasing Subsequence

## Intuition

Fix where the subsequence ends. Let `longest[i]` be the length of the longest strictly
increasing subsequence whose last element is `nums[i]`. The element before `nums[i]` in that
subsequence, if there is one, sits at some earlier index `j` with `nums[j] < nums[i]`, and the
part up to `j` must itself be a longest subsequence ending at `j`. So

```
longest[i] = 1 + max(longest[j] for j < i if nums[j] < nums[i])     (or 1 if no such j)
```

Pinning the last element is what makes the subproblems fit together: to extend a subsequence
you only need to know its final value, and here that value is `nums[j]` by definition.

## Approach 1: O(n²) dynamic programming

1. `longest = [1] * n`.
2. For `i` in `0..n-1`, for `j` in `0..i-1`: if `nums[j] < nums[i]`,
   `longest[i] = max(longest[i], longest[j] + 1)`.
3. Return `max(longest)`.

### Walkthrough

`nums = [10, 9, 2, 5, 3, 7, 101, 18]`

| i | nums[i] | smaller earlier elements (their `longest`) | longest[i] |
|---|---------|---------------------------------------------|------------|
| 0 | 10 | none | 1 |
| 1 | 9 | none | 1 |
| 2 | 2 | none | 1 |
| 3 | 5 | 2 (1) | 2 |
| 4 | 3 | 2 (1) | 2 |
| 5 | 7 | 2 (1), 5 (2), 3 (2) | 3 |
| 6 | 101 | 10 (1), 9 (1), 2 (1), 5 (2), 3 (2), 7 (3) | 4 |
| 7 | 18 | 10 (1), 9 (1), 2 (1), 5 (2), 3 (2), 7 (3) | 4 |

`max(longest) = 4`.

## Approach 2: O(n log n) with binary search (the reference)

Among all increasing subsequences of the same length, the one with the **smallest last value**
is the most useful, because anything that can extend another one can extend it too. So keep one
number per length:

> `tails[k]` = the smallest value that ends an increasing subsequence of length `k + 1`.

`tails` is always strictly increasing (a longer subsequence cannot end lower than the best
shorter one, since its own prefix is a shorter one). For each new `x`:

- find the first position `i` with `tails[i] >= x` (binary search, `bisect_left`);
- if there is none, `x` is larger than every tail: append it, the longest length grows by one;
- otherwise set `tails[i] = x`: a subsequence of length `i + 1` can now end in the smaller `x`.

The answer is `len(tails)`. Note that `tails` is **not** an actual subsequence of the input,
only a record of the best ending value for each length.

### Walkthrough

`nums = [10, 9, 2, 5, 3, 7, 101, 18]`

| x | bisect_left position | tails after |
|---|----------------------|-------------|
| 10 | 0 (append) | `[10]` |
| 9 | 0 (replace 10) | `[9]` |
| 2 | 0 (replace 9) | `[2]` |
| 5 | 1 (append) | `[2, 5]` |
| 3 | 1 (replace 5) | `[2, 3]` |
| 7 | 2 (append) | `[2, 3, 7]` |
| 101 | 3 (append) | `[2, 3, 7, 101]` |
| 18 | 3 (replace 101) | `[2, 3, 7, 18]` |

Length 4.

## Complexity

| Approach | Time | Space | In the tests (n = 2500) |
|----------|------|-------|--------------------------|
| All subsequences / recursion without memo | O(2ⁿ) | O(n) | never finishes |
| DP over the end index | O(n²) | O(n) | about 3 million steps: passes comfortably |
| `tails` + binary search | O(n log n) | O(n) | instant |

The reference file contains both: `lengthOfLIS` (binary search) and `lengthOfLIS_quadratic`.

## Common mistakes

- Returning `longest[-1]`. The best subsequence does not have to end at the last element.
- Using `<=` instead of `<`, or `bisect_right` instead of `bisect_left`. Both allow equal
  neighbours: `[2, 2, 3]` would give 3 instead of 2.
- Confusing subsequence with subarray and only counting contiguous runs.
- Greedy: walking left to right and taking every element larger than the last one taken.
  `[3, 5, 6, 2, 5, 4, 19, 5, 6, 7, 12]` → greedy finds 3, 5, 6, 19 and stops; the answer is 6.
- Believing `tails` is the subsequence itself. Its length is right; its contents may mix
  elements from different subsequences.

## Pattern takeaway

**"Best structure ending at index i" DP:** when a choice only needs to know the previous chosen
element, index the subproblem by the last element taken and look back over all compatible
earlier ones. This O(n²) look-back shape also solves "longest chain", "largest divisible
subset" and "maximum sum increasing subsequence". The `tails` trick (keep the best ending per
length, binary-search the slot) is the standard speed-up whenever "compatible" means "smaller".
