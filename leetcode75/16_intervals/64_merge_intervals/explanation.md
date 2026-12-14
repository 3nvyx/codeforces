# Explanation: 64. Merge Intervals

## Intuition

Unsorted, any interval might overlap any other, and one merge can cause the next. Sorted by
start, the picture is simple: walk left to right holding one growing block.

- If the next interval starts at or before the block's end, it overlaps the block. Stretch the
  block's end if the newcomer reaches further.
- If it starts after the block's end, there is a gap. Every later interval starts even further
  right (that is what sorted means), so nothing can ever touch this block again. It is final;
  start a new block.

That second point is the whole correctness argument: sorting by start turns "could overlap
anything" into "can only overlap the block I am holding".

## Approach

1. Sort the intervals by start.
2. For each `[start, end]`:
   - if there is a last block and `start <= last_block.end`: `last_block.end = max(last_block.end, end)`;
   - else append `[start, end]` as a new block.
3. Return the blocks.

## Walkthrough

`intervals = [[8, 10], [1, 3], [15, 18], [2, 6]]` → sorted: `[[1, 3], [2, 6], [8, 10], [15, 18]]`

| interval | last block | start <= last end? | blocks after |
|----------|------------|--------------------|--------------|
| [1, 3]   | none       | -                  | [[1, 3]] |
| [2, 6]   | [1, 3]     | 2 <= 3 yes         | [[1, 6]] |
| [8, 10]  | [1, 6]     | 8 <= 6 no          | [[1, 6], [8, 10]] |
| [15, 18] | [8, 10]    | 15 <= 10 no        | [[1, 6], [8, 10], [15, 18]] |

## Complexity

- **Time:** O(n log n) for the sort; the sweep is O(n).
- **Space:** O(n) for the sorted copy and the output.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Repeatedly find any overlapping pair and merge it | O(n²) or worse | O(n) | Times out at 50,000 intervals |
| Sort by start, then sweep (this one) | O(n log n) | O(n) | The standard answer |
| Mark covered points on a number line | O(n + range) | O(range) | Only when coordinates are small; easy to get touching vs. adjacent wrong |

## Common mistakes

- Writing `last.end = end` instead of `max(last.end, end)`. With `[[1, 4], [2, 3]]` that shrinks
  the block to `[1, 3]`.
- Forgetting to sort, or assuming the input is sorted because the first example is.
- Using `<` instead of `<=`, so `[1, 4]` and `[4, 5]` stay apart.
- Going too far the other way and merging `[1, 2]` with `[3, 4]`. They are neighbours on the
  integer line but share no point.
- Sorting by end instead of start. Then a late, long interval such as `[1, 10]` can arrive after
  blocks it should have absorbed were already finalized.

## Pattern takeaway

**Overlap questions on unsorted intervals: sort by start, then compare each interval only with
the block you are holding.** The sort is what makes a single pass enough.
