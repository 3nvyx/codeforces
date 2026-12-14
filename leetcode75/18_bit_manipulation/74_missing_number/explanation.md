# Explanation: 74. Missing Number

## Intuition

Line up two collections:

- the numbers that should exist: `0, 1, 2, ..., n`
- the numbers that do exist: `nums`

They are the same except that the first has one extra element, the missing number. XOR is
perfect for "everything pairs up except one", because of three facts:

- `a ^ a == 0` (a value cancels itself),
- `a ^ 0 == a`,
- XOR can be done in any order.

XOR everything from both collections together. Each number that is present shows up twice,
once from each side, and vanishes. The missing number shows up once and is all that remains.

Conveniently, the indices of `nums` are `0..n-1`, which is the "should exist" side except for
`n`. So one loop over `(index, value)` pairs, starting the accumulator at `n`, covers both
sides.

## Approach

1. `missing = len(nums)`.
2. For each index `i` and value `x`: `missing ^= i ^ x`.
3. Return `missing`.

## Walkthrough

`nums = [3, 0, 1]`, so `n = 3`.

| step | XOR in | missing (binary) | missing |
|------|--------|------------------|---------|
| start | n = 3 | 11 | 3 |
| i = 0, x = 3 | 0 ^ 3 = 3 | 11 ^ 11 = 00 | 0 |
| i = 1, x = 0 | 1 ^ 0 = 1 | 00 ^ 01 = 01 | 1 |
| i = 2, x = 1 | 2 ^ 1 = 3 | 01 ^ 11 = 10 | 2 |

Answer: 2. Seen as one big expression: `(0 ^ 1 ^ 2 ^ 3) ^ (3 ^ 0 ^ 1)`; the 0s, 1s and 3s pair
off and only `2` is left.

## Complexity

- **Time:** O(n). One pass.
- **Space:** O(1). One integer.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| For each `i` in `0..n`, test `i in nums` on the list | O(n²) | O(1) | Times out at 100,000 elements |
| Put `nums` in a set, then look for the absent `i` | O(n) | O(n) | Fine, but uses extra memory |
| Sort, then find the first index where `nums[i] != i` (else `n`) | O(n log n) | O(1) | Works |
| Sum formula: `n * (n + 1) // 2 - sum(nums)` | O(n) | O(1) | Equally good in Python; in fixed-width languages the sum can overflow, XOR cannot |
| XOR indices with values (this one) | O(n) | O(1) | |

## Common mistakes

- Forgetting `n` itself. The indices only run to `n - 1`, so start the accumulator at `n` (or
  add it at the end). Without that, `[0, 1]` returns 0 instead of 2.
- After sorting, returning nothing when every `nums[i] == i`; in that case the answer is `n`.
- Using `/` instead of `//` in the sum formula and returning a float such as `2.0`.
- Looping `for i in range(n)` over a *different* `n` than `len(nums)`; the range is defined by
  the length of the list.

## Pattern takeaway

**"Everything appears twice except one thing" → XOR it all together.** The pairs cancel and the
loner survives. Single Number is the same trick on a single list; here the second copy of each
number comes from the index range.
