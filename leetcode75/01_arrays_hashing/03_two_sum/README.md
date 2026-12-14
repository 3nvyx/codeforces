# 03. Two Sum

**LeetCode 1** · Easy · Arrays & Hashing

## Problem

You are given a list of integers `nums` and an integer `target`. Exactly one pair of positions
`i != j` satisfies `nums[i] + nums[j] == target`. Return those two indices as a list.

- The two indices may be returned in either order.
- You may not use the same position twice. (Two different positions holding the same value are fine.)

## Examples

```
Input:  nums = [2, 7, 11, 15], target = 9
Output: [0, 1]        # 2 + 7 == 9
```

```
Input:  nums = [3, 2, 4], target = 6
Output: [1, 2]        # 2 + 4. Not [0, 0]: you cannot reuse the 3
```

```
Input:  nums = [3, 3], target = 6
Output: [0, 1]        # equal values at different positions
```

## Constraints

- `2 <= len(nums) <= 100_000`
- `-1_000_000_000 <= nums[i], target <= 1_000_000_000`
- exactly one valid pair exists

LeetCode caps the length at 10,000, where checking every pair still squeaks through. The tests
here go bigger on purpose, so the O(n²) scan times out and you practice the one-pass solution.

## Your task

Fill in `Solution.twoSum` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 3
```

Stuck? Go in this order: `./lc hint 3` → `explanation.md` → `reference.py`.
