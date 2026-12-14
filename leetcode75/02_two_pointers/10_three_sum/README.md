# 10. 3Sum

**LeetCode 15** · Medium · Two Pointers

## Problem

You are given a list of integers `nums`. Find every triplet of values taken from three
*different positions* in the list whose sum is exactly `0`.

Return the triplets as a list of 3-element lists. Each distinct triplet must appear once: two
triplets are the same if they hold the same three values, in any order (`[-1, 0, 1]` and
`[1, -1, 0]` are one triplet). A value may be used as many times as it occurs in `nums`, so
`[0, 0, 0]` is a valid triplet only when there are at least three zeros.

The order of the triplets, and the order of the numbers inside a triplet, does not matter. If
no triplet sums to zero, return an empty list.

## Examples

```
Input:  nums = [-1, 0, 1, 2, -1, -4]
Output: [[-1, -1, 2], [-1, 0, 1]]
# -1 + -1 + 2 = 0 and -1 + 0 + 1 = 0. The second one can be formed with either -1,
# but it is still reported once.
```

```
Input:  nums = [0, 1, 1]
Output: []
```

```
Input:  nums = [0, 0, 0, 0]
Output: [[0, 0, 0]]   # four zeros, still one distinct triplet
```

## Constraints

- `3 <= len(nums) <= 3000`
- `-100_000 <= nums[i] <= 100_000`

## Your task

Fill in `Solution.threeSum` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 10
```

Stuck? Go in this order: `./lc hint 10` → `explanation.md` → `reference.py`.
