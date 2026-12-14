# Explanation: 01. Contains Duplicate

## Intuition

The question is really "have I seen this value before?", asked once per element. A hash set
answers that in constant time, so one pass over the list is enough.

## Approach

1. Start with an empty set `seen`.
2. For each `x` in `nums`:
   - if `x` is in `seen`, a duplicate exists: return `True`;
   - otherwise add `x` to `seen`.
3. If the loop ends, nothing repeated: return `False`.

## Walkthrough

`nums = [1, 2, 3, 1]`

| x | seen before the step | action |
|---|----------------------|--------|
| 1 | `{}`                 | add    |
| 2 | `{1}`                | add    |
| 3 | `{1, 2}`             | add    |
| 1 | `{1, 2, 3}`          | already there → `True` |

## Complexity

- **Time:** O(n). Each element gets one set lookup and at most one insert.
- **Space:** O(n) for the set in the worst case (all distinct).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Compare every pair | O(n²) | O(1) | Too slow for 100,000 elements |
| Sort, then compare neighbours | O(n log n) | O(1) extra* | Duplicates end up adjacent |
| Hash set (this one) | O(n) | O(n) | Trades memory for speed |
| `len(set(nums)) != len(nums)` | O(n) | O(n) | Same idea in one line, but no early exit |

\* ignoring the memory the sort itself uses.

## Common mistakes

- Reaching for nested loops out of habit. The constraint (`n` up to 100,000) is the signal that
  O(n²) will not pass.
- Using a `list` for `seen`: `x in some_list` is O(n), which quietly brings back O(n²).

## Pattern takeaway

**"Have I seen this before?" → hash set.** Trading O(n) memory for O(1) lookups is the core move
of this whole group; Two Sum and Longest Consecutive Sequence are the same trick with more on top.
