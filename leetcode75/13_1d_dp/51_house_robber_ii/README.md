# 51. House Robber II

**LeetCode 213** · Medium · 1-D Dynamic Programming

## Problem

Same rules as House Robber (problem 50), with one change: the houses stand in a **circle**.
`nums[i]` is the money in house `i`, house `i` is next to house `i + 1`, and in addition the
**last house is next to the first house**.

You may take the money from any set of houses as long as no two chosen houses are neighbours.
Return the largest total you can collect.

With a single house there are no neighbours at all, so you can simply rob it.

## Examples

```
Input:  nums = [2, 3, 2]
Output: 3             # houses 0 and 2 are neighbours in the circle, so take house 1
```

```
Input:  nums = [1, 2, 3, 1]
Output: 4             # houses 0 and 2
```

```
Input:  nums = [2, 1, 1, 2]
Output: 3             # in a row the answer would be 4 (first + last); the circle forbids it
```

```
Input:  nums = [5]
Output: 5
```

## Constraints

- `1 <= len(nums) <= 100`
- `0 <= nums[i] <= 1000`

## Your task

Fill in `Solution.rob` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 51
```

Stuck? Go in this order: `./lc hint 51` → `explanation.md` → `reference.py`.
