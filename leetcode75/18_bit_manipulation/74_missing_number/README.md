# 74. Missing Number

**LeetCode 268** · Easy · Bit Manipulation

## Problem

You are given a list `nums` of `n` **different** integers, each taken from the range `0` to `n`
inclusive. That range holds `n + 1` numbers, so exactly one of them is absent from the list.
Return the absent number.

`n` is not given separately: it is `len(nums)`. The list is in no particular order. The missing
number can be `0`, it can be `n` itself, or anything in between.

The goal is O(n) time; the challenge version also asks for O(1) extra memory.

## Examples

```
Input:  nums = [3, 0, 1]
Output: 2             # n = 3, the range is 0..3, and 2 is not there
```

```
Input:  nums = [0, 1]
Output: 2             # n = 2: the missing number is n itself
```

```
Input:  nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
Output: 8
```

```
Input:  nums = [1]
Output: 0             # n = 1, the range is 0..1
```

## Constraints

- `n == len(nums)`, `1 <= n <= 100_000` (LeetCode stops at 10,000; this kit goes higher so that
  an O(n²) search really times out)
- `0 <= nums[i] <= n`
- all values in `nums` are different

## Your task

Fill in `Solution.missingNumber` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 74
```

Stuck? Go in this order: `./lc hint 74` → `explanation.md` → `reference.py`.
