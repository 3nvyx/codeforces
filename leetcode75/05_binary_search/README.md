# 05 · Binary Search

## The pattern

Look at the middle element and use it to throw away half of the remaining candidates. Repeat.
The search space halves each step, so n elements need about log₂(n) steps: 20 steps for a
million elements.

Binary search does not strictly need a sorted array. It needs a question you can ask at `mid`
whose answer tells you, with certainty, which half cannot contain what you are looking for.
"Sorted" is just the most common reason such a question exists. In a rotated sorted array the
question changes ("which side of `mid` is still in order?") but the halving is the same.

## Reach for it when

- the data is sorted, or made of sorted pieces (rotated arrays)
- the problem statement asks for O(log n)
- there is a yes/no property that is false for a while and then true for the rest
  ("first position where…", "smallest value that works")
- you are guessing an answer and can check a guess faster than you can compute the answer

## Templates

```python
# 1. Find an exact value in a sorted list (closed interval [lo, hi])
lo, hi = 0, len(a) - 1
while lo <= hi:
    mid = (lo + hi) // 2
    if a[mid] == target:
        return mid
    if a[mid] < target:
        lo = mid + 1
    else:
        hi = mid - 1
return -1

# 2. Find a boundary: the first index where condition(i) is True
#    (condition is False, False, ..., True, True; lo ends ON the answer)
lo, hi = 0, len(a) - 1
while lo < hi:
    mid = (lo + hi) // 2
    if condition(mid):
        hi = mid            # mid might be the answer: keep it
    else:
        lo = mid + 1        # mid is not the answer: drop it
return lo

# 3. Rotated sorted array: one half around mid is always in order
if a[lo] <= a[mid]:         # left half lo..mid is sorted
    ...                     # is the target inside it? then go left, else go right
else:                       # right half mid..hi is sorted
    ...
```

Two rules prevent almost every binary search bug:

- Decide what `lo` and `hi` mean (both still candidates? `hi` already excluded?) and keep that
  meaning on every line.
- Every iteration must shrink the interval. With `while lo < hi` and `mid` rounded down, the
  safe moves are `lo = mid + 1` and `hi = mid`. Writing `lo = mid` there loops forever.

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 17 | Find Minimum in Rotated Sorted Array | 153 | Medium | compare `nums[mid]` with `nums[hi]` to see which side holds the drop |
| 18 | Search in Rotated Sorted Array | 33 | Medium | find the sorted half, check whether the target is inside it |

## Python tools worth knowing cold

- `mid = (lo + hi) // 2` (Python integers do not overflow, so no `lo + (hi - lo) // 2` needed)
- `bisect.bisect_left(a, x)`: first index `i` with `a[i] >= x`;
  `bisect.bisect_right(a, x)`: first index with `a[i] > x` (sorted lists only)
- chained comparisons read like maths: `if a[lo] <= target < a[mid]:`
- `min(a)`, `a.index(x)` and `x in a` are all O(n) scans: fine for checking your work, not a
  binary search
