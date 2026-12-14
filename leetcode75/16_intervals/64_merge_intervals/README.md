# 64. Merge Intervals

**LeetCode 56** · Medium · Intervals

## Problem

You are given a list of closed intervals `[start, end]` in no particular order. Some of them may
overlap. Merge every group of overlapping intervals into one interval, and return the resulting
list: intervals that do not overlap each other and together cover exactly the same points as the
input.

Two intervals overlap if they share at least one point. Touching counts: `[1, 4]` and `[4, 5]`
merge into `[1, 5]`. But `[1, 2]` and `[3, 4]` stay separate, because nothing lies in both.

The merged intervals may be returned **in any order**.

## Examples

```
Input:  intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
Output: [[1, 6], [8, 10], [15, 18]]     # [1, 3] and [2, 6] overlap
```

```
Input:  intervals = [[1, 4], [4, 5]]
Output: [[1, 5]]                        # touching intervals merge
```

```
Input:  intervals = [[2, 3], [4, 5], [1, 10]]
Output: [[1, 10]]                       # one interval swallows the others
```

```
Input:  intervals = [[1, 4]]
Output: [[1, 4]]
```

## Constraints

- `1 <= len(intervals) <= 50_000` (LeetCode stops at 10,000; this kit goes higher so that
  comparing every pair really times out)
- `intervals[i] = [start, end]` with `0 <= start <= end <= 1_000_000`
- the input is not sorted and may contain duplicates

## Your task

Fill in `Solution.merge` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 64
```

Stuck? Go in this order: `./lc hint 64` → `explanation.md` → `reference.py`.
