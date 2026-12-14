# 56. Maximum Product Subarray

**LeetCode 152** · Medium · 1-D Dynamic Programming

## Problem

Given a list of integers `nums`, find the contiguous, non-empty subarray whose elements have the
largest **product**, and return that product.

A subarray is a run of neighbouring elements: `nums[i], nums[i+1], ..., nums[j]`. A single
element is a subarray, so for a one-element list the answer is that element, even when it is
negative.

## Examples

```
Input:  nums = [2, 3, -2, 4]
Output: 6             # [2, 3]
```

```
Input:  nums = [-2, 0, -1]
Output: 0             # [0]. The product of [-2, -1] is not available: they are not neighbours
```

```
Input:  nums = [-2, 3, -4]
Output: 24            # the whole list: the two negatives cancel
```

```
Input:  nums = [-2]
Output: -2
```

## Constraints

- `1 <= len(nums) <= 20_000`
- `-10 <= nums[i] <= 10`
- the product of every subarray fits in a signed 32-bit integer

The three largest tests allow 1 second instead of the usual 2. A single pass over the list needs
a few milliseconds.

## Your task

Fill in `Solution.maxProduct` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 56
```

Stuck? Go in this order: `./lc hint 56` → `explanation.md` → `reference.py`.
