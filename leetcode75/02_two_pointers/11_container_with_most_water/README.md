# 11. Container With Most Water

**LeetCode 11** · Medium · Two Pointers

## Problem

You are given a list `height`. Picture a vertical line of length `height[i]` standing on the
x-axis at position `x = i`, one line per index.

Pick any two lines. Together with the x-axis they form a container. Water fills it up to the
top of the *shorter* line (the container cannot be tilted), so it holds

```
min(height[i], height[j]) * (j - i)
```

units of water. Lines standing between the two chosen ones do not matter. Return the largest
amount of water any pair of lines can hold.

## Examples

```
Input:  height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
Output: 49            # lines at index 1 (height 8) and 8 (height 7): min(8, 7) * 7
```

```
Input:  height = [1, 1]
Output: 1
```

```
Input:  height = [1, 2, 4, 3]
Output: 4             # index 1 and 3: min(2, 3) * 2. The two tallest lines only hold 3.
```

## Constraints

- `2 <= len(height) <= 100_000`
- `0 <= height[i] <= 10_000`

## Your task

Fill in `Solution.maxArea` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 11
```

Stuck? Go in this order: `./lc hint 11` → `explanation.md` → `reference.py`.
