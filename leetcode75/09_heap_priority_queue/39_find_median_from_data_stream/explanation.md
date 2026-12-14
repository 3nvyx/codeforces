# Explanation: 39. Find Median from Data Stream

## Intuition

Sort the numbers in your head and cut the row in the middle:

    smaller half | larger half
    1  2  5      | 8  9  12

The median only depends on the two numbers next to the cut: the **largest** of the smaller half
and the **smallest** of the larger half. A heap is exactly the structure that gives you the
largest (or smallest) element of a changing collection cheaply, without keeping the rest in
order.

So keep the smaller half in a max-heap and the larger half in a min-heap, and maintain two
rules after every insertion:

1. **Order:** every value in `small` is ≤ every value in `large`.
2. **Balance:** `small` has the same number of elements as `large`, or exactly one more.

With both rules in place, the tops of the heaps are the values next to the cut.

## Approach

`small` is a max-heap (in Python: a `heapq` min-heap of negated values), `large` is a min-heap.

**addNum(num)**

1. Push `num` onto `small`.
2. Pop the largest value of `small` and push it onto `large`. Rule 1 holds again: everything
   still in `small` is ≤ the value that just moved, and it was already ≤ everything in `large`
   (the old members of `small` by rule 1; `num`, if it stayed, because it is ≤ the old top of
   `small`).
3. If `large` now has more elements than `small`, pop the smallest value of `large` and push it
   onto `small`. Rule 2 holds again.

**findMedian()**

- If `small` has more elements: return its top.
- Otherwise: return the average of the two tops.

## Walkthrough

Adding 5, 2, 8, 1 (tops shown first):

| Add | After step 1–2 | After step 3 | `small` (max on top) | `large` (min on top) | Median |
|-----|----------------|--------------|----------------------|----------------------|--------|
| 5 | small `[]`, large `[5]` | 5 moves back | `[5]` | `[]` | 5.0 |
| 2 | small `[2]`, large `[5]` | nothing to do | `[2]` | `[5]` | (2 + 5) / 2 = 3.5 |
| 8 | small `[2]`, large `[5, 8]` | 5 moves back | `[5, 2]` | `[8]` | 5.0 |
| 1 | small `[2, 1]`, large `[5, 8]` | nothing to do | `[2, 1]` | `[5, 8]` | (2 + 5) / 2 = 3.5 |

Check the last row: sorted, the numbers are 1, 2, 5, 8 and the median is 3.5.

## Complexity

- **addNum:** O(log n). A constant number of heap pushes and pops.
- **findMedian:** O(1). It only looks at the tops.
- **Space:** O(n). Every number is stored once.

## Other approaches

| Approach | addNum | findMedian | Note |
|----------|--------|------------|------|
| Two heaps (this one) | O(log n) | O(1) | The intended solution |
| Append, and sort a copy in `findMedian` | O(1) | O(n log n) | Far too slow with many queries |
| Append, and sort the list in place in `findMedian` | O(1) | O(n) or more | Python's sort is quick on an almost-sorted list, but it is still a full pass per query; the tight test rejects it |
| Keep a sorted list with `bisect.insort` | O(n) | O(1) | The shift is a fast memory move, so it is quick in practice for these sizes, but it does not scale like a heap |

## Common mistakes

- Forgetting to negate when pushing to or reading from the max-heap, so `small` hands out its
  minimum.
- Pushing to one heap based on a comparison with a top and never rebalancing: the sizes drift
  apart and the tops are no longer in the middle.
- Integer division: `(a + b) // 2` turns 1.5 into 1 and -1.5 into -2. Use `/`.
- Reading a top of an empty heap. With rule 2, `small` is never empty after the first add, and
  `large` is only read when the sizes are equal.
- Removing elements inside `findMedian`. Queries must leave the data untouched.

## Pattern takeaway

**Two heaps facing each other keep track of a "middle".** More generally: when you repeatedly
need the smallest or largest of a changing collection, a heap gives it in O(log n) per change.
The same tool solves top-k problems (keep a heap of size k) and merging sorted sequences.
