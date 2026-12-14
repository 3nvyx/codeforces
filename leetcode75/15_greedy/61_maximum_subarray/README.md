# 61. Maximum Subarray

**LeetCode 53** · Medium · Greedy

## Problem

You are given a list of integers `nums`, which may contain negative numbers. A *subarray* is a
run of one or more neighbouring elements: `nums[i], nums[i+1], ..., nums[j]` with nothing skipped.
Among all subarrays, find the one whose elements add up to the largest total, and return that
total (the sum only, not the subarray).

The subarray must contain at least one element. So when every number is negative the answer is
the largest single element, not `0`.

## Examples

```
Input:  nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
Output: 6             # the run [4, -1, 2, 1]
```

```
Input:  nums = [5, 4, -1, 7, 8]
Output: 23            # the whole list: crossing the -1 is worth it
```

```
Input:  nums = [-3, -1, -2]
Output: -1            # all negative: take the least bad single element
```

```
Input:  nums = [1]
Output: 1
```

## Constraints

- `1 <= len(nums) <= 100_000`
- `-10_000 <= nums[i] <= 10_000`

## Your task

Fill in `Solution.maxSubArray` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 61
```

Stuck? Go in this order: `./lc hint 61` → `explanation.md` → `reference.py`.
