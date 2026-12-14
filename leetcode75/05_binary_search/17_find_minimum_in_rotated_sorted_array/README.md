# 17. Find Minimum in Rotated Sorted Array

**LeetCode 153** · Medium · Binary Search

## Problem

Take a list of **distinct** integers sorted in ascending order and *rotate* it: move some number
of elements (possibly none) from the front to the back, keeping their order. For example
`[0, 1, 2, 4, 5, 6, 7]` rotated by four becomes `[4, 5, 6, 7, 0, 1, 2]`. Rotating by zero, or by
the full length, leaves the list sorted.

You are given the rotated list `nums`. Return its smallest element.

**The goal is O(log n) time.** That is the whole point of the problem and what an interviewer
will ask for. Be aware that the tests cannot enforce it: a plain linear scan such as `min(nums)`
is so fast in Python that it passes every test here, even the one with a million elements.
Passing with a scan does not count as solving this one. Write the binary search.

## Examples

```
Input:  nums = [3, 4, 5, 1, 2]
Output: 1
```

```
Input:  nums = [4, 5, 6, 7, 0, 1, 2]
Output: 0
```

```
Input:  nums = [11, 13, 15, 17]
Output: 11            # not rotated at all
```

## Constraints

- `1 <= len(nums)`; LeetCode stops at 5,000 elements, the tests here go up to 1,000,000
- all values are distinct integers
- `nums` is an ascending list rotated between 0 and `len(nums)` times

## Your task

Fill in `Solution.findMin` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 17
```

Stuck? Go in this order: `./lc hint 17` → `explanation.md` → `reference.py`.
