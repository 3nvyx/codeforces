# 63. Insert Interval

**LeetCode 57** · Medium · Intervals

## Problem

`intervals` is a list of closed intervals `[start, end]`. It is already tidy: sorted by `start`
in increasing order, and no two intervals overlap or even touch. You are also given one more
interval, `newInterval = [start, end]`.

Add `newInterval` to the list so that the result is tidy again: still sorted by `start`, still
with no overlaps. If the new interval overlaps existing ones, merge them all into a single
interval that covers the same points. Intervals that merely touch count as overlapping here:
`[1, 3]` and `[3, 6]` become `[1, 6]`.

Return the resulting list. The order matters (sorted by start). You may build a new list or
modify the one you were given. `intervals` can be empty, in which case the answer is just
`[newInterval]`.

## Examples

```
Input:  intervals = [[1, 3], [6, 9]], newInterval = [2, 5]
Output: [[1, 5], [6, 9]]            # [2, 5] overlaps [1, 3]
```

```
Input:  intervals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], newInterval = [4, 8]
Output: [[1, 2], [3, 10], [12, 16]] # [4, 8] swallows [3, 5], [6, 7] and [8, 10]
```

```
Input:  intervals = [], newInterval = [5, 7]
Output: [[5, 7]]
```

```
Input:  intervals = [[3, 5]], newInterval = [7, 8]
Output: [[3, 5], [7, 8]]            # no overlap: it simply goes at the end
```

## Constraints

- `0 <= len(intervals) <= 10_000`
- every interval, including `newInterval`, is `[start, end]` with `0 <= start <= end <= 100_000`
- `intervals` is sorted by `start` and its intervals neither overlap nor touch

## Your task

Fill in `Solution.insert` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 63
```

Stuck? Go in this order: `./lc hint 63` → `explanation.md` → `reference.py`.
