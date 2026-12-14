# 65. Non-overlapping Intervals

**LeetCode 435** · Medium · Intervals

## Problem

You are given a list of intervals `[start, end]`. Remove as few of them as possible so that no
two of the remaining intervals overlap. Return how many you had to remove (just the count).

Here two intervals overlap when they share more than a single boundary point. Intervals that
only touch are fine: `[1, 2]` and `[2, 3]` do **not** overlap, so both can stay. `[1, 3]` and
`[2, 4]` do overlap. Two identical intervals overlap each other.

If nothing overlaps to begin with, the answer is `0`.

## Examples

```
Input:  intervals = [[1, 2], [2, 3], [3, 4], [1, 3]]
Output: 1             # remove [1, 3]; the other three only touch
```

```
Input:  intervals = [[1, 2], [1, 2], [1, 2]]
Output: 2             # three copies: only one can stay
```

```
Input:  intervals = [[1, 2], [2, 3]]
Output: 0             # touching is not overlapping
```

```
Input:  intervals = [[1, 100], [2, 3], [4, 5], [6, 7]]
Output: 1             # remove the long one, keep the three short ones
```

## Constraints

- `1 <= len(intervals) <= 100_000`
- `intervals[i] = [start, end]` with `-50_000 <= start < end <= 50_000`
- the input is not sorted and may contain duplicates

## Your task

Fill in `Solution.eraseOverlapIntervals` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 65
```

Stuck? Go in this order: `./lc hint 65` → `explanation.md` → `reference.py`.
