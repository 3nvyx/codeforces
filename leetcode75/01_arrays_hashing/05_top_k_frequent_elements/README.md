# 05. Top K Frequent Elements

**LeetCode 347** · Medium · Arrays & Hashing

## Problem

You are given a list of integers `nums` and an integer `k`. Return the `k` values that occur most
often in `nums`.

- The answer can be in any order.
- The input is always chosen so that the answer is unique (there is never a tie for the k-th place).

## Examples

```
Input:  nums = [1, 1, 1, 2, 2, 3], k = 2
Output: [1, 2]        # 1 appears three times, 2 twice, 3 once
```

```
Input:  nums = [7], k = 1
Output: [7]
```

```
Input:  nums = [4, 4, 5, 6], k = 1
Output: [4]
```

## Constraints

- `1 <= len(nums) <= 100_000`
- `-10_000 <= nums[i] <= 100_000`
- `1 <= k <=` number of distinct values in `nums`
- the answer is unique

**Goal:** better than O(n log n), where n is `len(nums)`. A sort-based solution passes the tests,
but try to find the O(n) one.

## Your task

Fill in `Solution.topKFrequent` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 5
```

Stuck? Go in this order: `./lc hint 5` → `explanation.md` → `reference.py`.
