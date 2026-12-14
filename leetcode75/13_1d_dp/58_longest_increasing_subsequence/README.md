# 58. Longest Increasing Subsequence

**LeetCode 300** · Medium · 1-D Dynamic Programming

## Problem

Given a list of integers `nums`, return the length of its longest **strictly increasing
subsequence**.

A subsequence is what remains after deleting any number of elements (possibly none) without
changing the order of the rest. The chosen elements do not have to be next to each other.
Strictly increasing means each chosen element is **greater than** the one before it; equal
values do not count as increasing.

## Examples

```
Input:  nums = [10, 9, 2, 5, 3, 7, 101, 18]
Output: 4             # for example 2, 3, 7, 101 (or 2, 5, 7, 18)
```

```
Input:  nums = [0, 1, 0, 3, 2, 3]
Output: 4             # 0, 1, 2, 3
```

```
Input:  nums = [7, 7, 7, 7]
Output: 1             # equal values cannot follow each other
```

## Constraints

- `1 <= len(nums) <= 2500`
- `-10_000 <= nums[i] <= 10_000`

Both the O(n²) dynamic program and the O(n log n) method pass the tests.

## Your task

Fill in `Solution.lengthOfLIS` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 58
```

Stuck? Go in this order: `./lc hint 58` → `explanation.md` → `reference.py`.
