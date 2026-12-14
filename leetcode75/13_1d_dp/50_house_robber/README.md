# 50. House Robber

**LeetCode 198** · Medium · 1-D Dynamic Programming

## Problem

Houses stand in a row. `nums[i]` is the amount of money in house `i`. You may take the money from
any set of houses as long as **no two chosen houses are next to each other** (choosing houses
`i` and `i + 1` together sets off the alarm).

Return the largest total you can collect.

## Examples

```
Input:  nums = [1, 2, 3, 1]
Output: 4             # houses 0 and 2: 1 + 3
```

```
Input:  nums = [2, 7, 9, 3, 1]
Output: 12            # houses 0, 2 and 4: 2 + 9 + 1
```

```
Input:  nums = [2, 1, 1, 2]
Output: 4             # houses 0 and 3. You are allowed to skip two houses in a row
```

## Constraints

- `1 <= len(nums) <= 100`
- `0 <= nums[i] <= 400`

## Your task

Fill in `Solution.rob` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 50
```

Stuck? Go in this order: `./lc hint 50` → `explanation.md` → `reference.py`.
