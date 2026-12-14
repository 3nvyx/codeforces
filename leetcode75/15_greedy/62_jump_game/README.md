# 62. Jump Game

**LeetCode 55** · Medium · Greedy

## Problem

You stand on index `0` of a list of non-negative integers `nums`. The number at your current
index is the *longest* jump you may make from there: from index `i` you can move forward to any
index from `i + 1` up to `i + nums[i]` (shorter jumps are allowed, backward jumps are not). A `0`
means you cannot move from that index at all.

Return `True` if there is some sequence of jumps that lands on the last index, and `False` if
there is none. If the list has a single element you are already standing on the last index, so
the answer is `True` whatever its value.

## Examples

```
Input:  nums = [2, 3, 1, 1, 4]
Output: True          # 0 -> 1 (jump 1), then 1 -> 4 (jump 3)
```

```
Input:  nums = [3, 2, 1, 0, 4]
Output: False         # every route ends on index 3, whose value is 0
```

```
Input:  nums = [2, 0, 0]
Output: True          # jump straight over the zero at index 1
```

```
Input:  nums = [0]
Output: True          # already on the last index
```

## Constraints

- `1 <= len(nums) <= 100_000` (LeetCode stops at 10,000; this kit goes higher so that a
  quadratic solution really times out)
- `0 <= nums[i] <= 100_000`

## Your task

Fill in `Solution.canJump` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 62
```

Stuck? Go in this order: `./lc hint 62` → `explanation.md` → `reference.py`.
