# 39. Find Median from Data Stream

**LeetCode 295** · Hard · Heap / Priority Queue

## Problem

The **median** of a collection of numbers is the middle value once the numbers are sorted. If
the count is even there is no single middle value, and the median is the average of the two
middle ones.

- `[2, 3, 4]` → median `3`
- `[2, 3]` → median `(2 + 3) / 2 = 2.5`

Numbers arrive one at a time, and at any moment you may be asked for the median of everything
received so far. Implement a class `MedianFinder`:

- `MedianFinder()` starts with no numbers.
- `addNum(num)` adds the integer `num`. Returns nothing.
- `findMedian()` returns the median of all numbers added so far, as a float.

The same number may be added several times; every copy counts. Asking for the median does not
change anything. Answers within `0.00001` of the exact value are accepted.

## Examples

```
mf = MedianFinder()
mf.addNum(1)
mf.addNum(2)
mf.findMedian()      # 1.5    numbers so far: [1, 2]
mf.addNum(3)
mf.findMedian()      # 2.0    numbers so far: [1, 2, 3]
```

The tests write this as three lists, LeetCode style:

```
Operations: ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
Arguments:  [[], [1], [2], [], [3], []]
Expected:   [None, None, None, 1.5, None, 2.0]
```

## Constraints

- `-100_000 <= num <= 100_000`
- `findMedian` is only called after at least one number has been added.
- At most `50_000` calls in total to `addNum` and `findMedian`.
- The three big tests make all 50,000 calls. The last one (25,000 adds, then 25,000 median
  queries) has a tighter time limit of 0.5 s instead of the usual 2 s, because re-sorting the
  whole list on every call would otherwise slip through. A solution that does a small, bounded
  amount of work per call finishes it in a few hundredths of a second.

## Your task

Fill in the three methods of `MedianFinder` in `solution.py`, then press **Cmd+Shift+B** or
run:

```bash
./lc test 39
```

Stuck? Go in this order: `./lc hint 39` → `explanation.md` → `reference.py`.
