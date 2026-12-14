# 08. Longest Consecutive Sequence

**LeetCode 128** · Medium · Arrays & Hashing

## Problem

You are given an unsorted list of integers `nums`. Find the longest run of consecutive integers
(`x, x+1, x+2, ...`) whose members all appear somewhere in `nums`, and return its length.

- The numbers of the run can be anywhere in the list; they do not have to be next to each other
  or in order.
- Duplicates count once: `[1, 2, 2, 3]` contains the run `1, 2, 3` of length 3.
- An empty list has no run: return `0`.

The algorithm must run in O(n) time.

## Examples

```
Input:  nums = [100, 4, 200, 1, 3, 2]
Output: 4             # the run 1, 2, 3, 4
```

```
Input:  nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
Output: 9             # 0 through 8
```

```
Input:  nums = []
Output: 0
```

## Constraints

- `0 <= len(nums) <= 100_000`
- `-1_000_000_000 <= nums[i] <= 1_000_000_000`

## Your task

Fill in `Solution.longestConsecutive` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 8
```

Stuck? Go in this order: `./lc hint 8` → `explanation.md` → `reference.py`.
