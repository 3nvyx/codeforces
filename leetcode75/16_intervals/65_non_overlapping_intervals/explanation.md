# Explanation: 65. Non-overlapping Intervals

## Intuition

Minimum removals = `n` minus the **maximum number of intervals that can stay**. So the real
question is: what is the largest set of mutually non-overlapping intervals? That is the classic
interval-scheduling problem, and its answer is a greedy: **always keep the interval that ends
first**.

Why that is safe (an exchange argument): take any best possible set, and look at its first
interval, `A`. Let `E` be the interval with the earliest end overall. `E` ends no later than `A`,
so swapping `A` out and `E` in cannot create a clash with the rest of the set (everything else
starts after `A` ends, so also after `E` ends). The set is still valid and just as large. So
some best set contains `E`. Keep `E`, throw away everything that overlaps it, and repeat the
same argument on what is left.

Sorting by end makes "the earliest-ending interval that is still compatible" simply the next
one in the list whose start is not before the last kept end.

## Approach

1. Sort by end.
2. `last_end = -infinity`, `kept = 0`.
3. For each `[start, end]`: if `start >= last_end`, keep it (`kept += 1`, `last_end = end`);
   otherwise skip it.
4. Return `len(intervals) - kept`.

## Walkthrough

`intervals = [[1, 100], [2, 3], [4, 5], [6, 7]]` → sorted by end: `[[2, 3], [4, 5], [6, 7], [1, 100]]`

| interval | last_end | start >= last_end? | action | kept |
|----------|----------|--------------------|--------|------|
| [2, 3]   | -inf     | yes                | keep   | 1    |
| [4, 5]   | 3        | 4 >= 3 yes         | keep   | 2    |
| [6, 7]   | 5        | 6 >= 5 yes         | keep   | 3    |
| [1, 100] | 7        | 1 >= 7 no          | skip   | 3    |

Removed: 4 - 3 = 1. Sorting by start instead would have met `[1, 100]` first and, if it were
kept, lost all three short intervals.

## Complexity

- **Time:** O(n log n) for the sort; the sweep is O(n).
- **Space:** O(n) for the sorted copy (O(1) if you sort in place).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| DP: longest chain of compatible intervals ending at each one | O(n²) | O(n) | Correct, but times out at 100,000 intervals |
| Sort by start; on a clash, drop whichever of the two ends later | O(n log n) | O(1) | Also correct: count a removal and keep `min` of the two ends |
| Sort by end, keep the earliest finisher (this one) | O(n log n) | O(1) | Easiest to prove |

## Common mistakes

- Sorting by start and always keeping the earlier interval. `[[1, 100], [2, 3], [4, 5], [6, 7]]`
  then costs 3 removals instead of 1.
- Using `start > last_end` and treating touching intervals as overlapping. `[[1, 2], [2, 3]]`
  needs 0 removals.
- Counting overlapping *pairs*. In `[[1, 10], [2, 3], [4, 5]]` there are two overlapping pairs
  but removing the single interval `[1, 10]` fixes both.
- Returning the number kept instead of the number removed.

## Pattern takeaway

**"Remove the fewest" = "keep the most" → sort by end and take every interval that starts after
the last one you kept.** Earliest-finish-first is the greedy behind activity selection, Minimum
Number of Arrows to Burst Balloons, and most "maximum number of non-overlapping things"
questions.
