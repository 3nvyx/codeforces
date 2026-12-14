# 18. Search in Rotated Sorted Array

**LeetCode 33** · Medium · Binary Search

## Problem

A list of **distinct** integers was sorted in ascending order and then *rotated*: some number of
elements (possibly none) were moved from the front to the back, keeping their order. For example
`[0, 1, 2, 4, 5, 6, 7]` can become `[4, 5, 6, 7, 0, 1, 2]`.

You are given the rotated list `nums` and an integer `target`. Return the index of `target` in
`nums`, or `-1` if it is not there. You are not told how far the list was rotated.

**The goal is O(log n) time.** As with problem 17, the tests cannot enforce this: a linear scan
such as `nums.index(target)` is fast enough in Python to pass every test here, including the
ones with a million elements. Passing with a scan does not count as solving this one. Write the
binary search.

## Examples

```
Input:  nums = [4, 5, 6, 7, 0, 1, 2], target = 0
Output: 4
```

```
Input:  nums = [4, 5, 6, 7, 0, 1, 2], target = 3
Output: -1
```

```
Input:  nums = [1], target = 0
Output: -1
```

## Constraints

- `1 <= len(nums)`; LeetCode stops at 5,000 elements, the tests here go up to 1,000,000
- all values in `nums` are distinct integers
- `nums` is an ascending list rotated between 0 and `len(nums)` times
- `target` is any integer

## Your task

Fill in `Solution.search` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 18
```

Stuck? Go in this order: `./lc hint 18` → `explanation.md` → `reference.py`.
