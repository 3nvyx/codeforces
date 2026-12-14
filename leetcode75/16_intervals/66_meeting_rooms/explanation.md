# Explanation: 66. Meeting Rooms

## Intuition

Put the meetings in the order they start. Now a clash can be spotted locally: a meeting clashes
with the one before it exactly when it starts before that one has ended.

Is checking only neighbours enough? Yes. Suppose meetings `i` and `j` clash, with `i` earlier in
the sorted order and `j` not directly after it. Then `start_j < end_i`. The meeting right after
`i`, call it `i+1`, starts no later than `j` does, so `start_(i+1) <= start_j < end_i`. That
means `i` and `i+1` clash as well. So whenever any clash exists, a neighbouring pair shows it.

## Approach

1. Sort the meetings by start time.
2. For each meeting after the first: if `start < previous.end`, return `False`.
3. Return `True`.

## Walkthrough

`intervals = [[0, 30], [15, 20], [5, 10]]` → sorted: `[[0, 30], [5, 10], [15, 20]]`

| previous | current  | current.start < previous.end? |
|----------|----------|-------------------------------|
| [0, 30]  | [5, 10]  | 5 < 30 yes → return `False`   |

`intervals = [[5, 10], [0, 5]]` → sorted: `[[0, 5], [5, 10]]`

| previous | current  | current.start < previous.end? |
|----------|----------|-------------------------------|
| [0, 5]   | [5, 10]  | 5 < 5 no                      |

Loop ends → `True`.

## Complexity

- **Time:** O(n log n) for the sort; the scan is O(n).
- **Space:** O(n) for the sorted copy (O(1) extra if you sort in place).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Compare every pair | O(n²) | O(1) | Times out at 50,000 meetings |
| Sort, compare neighbours (this one) | O(n log n) | O(1) | The expected answer |
| Mark every time unit in a boolean array | O(n + total length) | O(range) | Only reasonable when times are small |

## Common mistakes

- Comparing neighbours in the *input* order without sorting. `[[1, 5], [8, 9], [4, 6]]` has no
  clash between input neighbours, yet `[1, 5]` and `[4, 6]` overlap.
- Using `<=`, which turns back-to-back meetings such as `[0, 5]` and `[5, 10]` into a clash.
- Crashing on the empty list by reading `intervals[0]` before checking the length.
- Comparing the current start with the previous *start* instead of the previous *end*.

## Pattern takeaway

**After sorting by start, overlap is a neighbour property.** If nothing overlaps its
predecessor, nothing overlaps at all. Meeting Rooms II asks the follow-up: when they do overlap,
how many at once?
