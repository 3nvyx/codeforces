# Explanation: 63. Insert Interval

## Intuition

The input is already sorted and free of overlaps, so the new interval can only disturb one
contiguous stretch of it. Reading left to right, the existing intervals come in three groups, in
this order:

1. those that end before the new one starts (`end < new_start`): untouched;
2. those that overlap or touch the new one: they all collapse, together with the new interval,
   into a single interval running from the smallest start to the largest end;
3. those that start after the new one ends (`start > new_end`): untouched.

Any of the groups may be empty. That covers "insert at the front", "insert at the end" and
"empty list" with no special cases.

Why group 2 is exactly "`start <= new_end`" once group 1 is done: after phase 1 the current
interval has `end >= new_start`. If it also has `start <= new_end`, the two ranges share a point,
so they overlap. Widening the new interval while absorbing keeps the test valid for the next one.

## Approach

1. Copy intervals to `result` while `intervals[i].end < start`.
2. While `intervals[i].start <= end`: widen `start = min(start, intervals[i].start)` and
   `end = max(end, intervals[i].end)`, and skip that interval.
3. Append `[start, end]`.
4. Append everything that is left.

## Walkthrough

`intervals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]`, `newInterval = [4, 8]`

| interval | test                         | action                  | new interval | result so far |
|----------|------------------------------|-------------------------|--------------|---------------|
| [1, 2]   | end 2 < start 4              | copy (phase 1)          | [4, 8]       | [[1, 2]]      |
| [3, 5]   | end 5 >= 4, start 3 <= 8     | absorb (phase 2)        | [3, 8]       | [[1, 2]]      |
| [6, 7]   | start 6 <= 8                 | absorb                  | [3, 8]       | [[1, 2]]      |
| [8, 10]  | start 8 <= 8 (touching)      | absorb                  | [3, 10]      | [[1, 2]]      |
| [12, 16] | start 12 > 10                | phase 2 ends: append new, then copy | - | [[1, 2], [3, 10], [12, 16]] |

## Complexity

- **Time:** O(n). Each interval is looked at once.
- **Space:** O(n) for the result list (O(1) besides the output).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Append, sort, then run Merge Intervals | O(n log n) | O(n) | Works and is quick to write, but ignores that the input is sorted |
| Binary search for the first and last overlapping interval, then slice | O(log n) search + O(n) copy | O(n) | Faster search, same overall cost because the output must be built |
| Three-phase linear scan (this one) | O(n) | O(n) | |

## Common mistakes

- Using `<` where touching should merge, or the reverse. `[1, 3]` plus `[3, 6]` must give
  `[1, 6]`: phase 1 uses strict `end < start`, phase 2 uses `start <= end`.
- Setting the merged end to the new interval's end instead of the maximum. Inserting `[2, 3]`
  into `[[1, 10]]` must leave `[1, 10]`.
- Appending the new interval only inside the overlap branch, so it is lost when nothing
  overlaps, when it belongs at the very end, or when the list is empty.
- Deleting from the list while looping over it by index. Building a fresh result list avoids
  the whole problem.

## Pattern takeaway

**On sorted intervals, think "before / overlapping / after".** The overlapping group is always
one contiguous stretch, and it merges into `[min start, max end]`. Merge Intervals is the same
idea after you sort the input yourself.
