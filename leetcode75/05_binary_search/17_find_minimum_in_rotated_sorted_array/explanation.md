# Explanation: 17. Find Minimum in Rotated Sorted Array

## Intuition

After rotation the list looks like this: an ascending run of large values, one drop, then an
ascending run of small values (if it was not rotated there is just one run).

```
[4, 5, 6, 7,  0, 1, 2]
 big run      small run, starts at the minimum
```

The minimum is the start of the small run. Every element of the small run is `<=` the last
element of the list, and every element of the big run is `>` it. So comparing `nums[mid]` with
`nums[hi]` tells you which run `mid` is in, and therefore on which side the drop lies. One
comparison discards half the range: binary search.

## Approach

Keep a range `[lo, hi]` that always contains the minimum.

1. `lo = 0`, `hi = n - 1`.
2. While `lo < hi`, let `mid = (lo + hi) // 2`:
   - `nums[mid] > nums[hi]`: `mid` is in the big run, so the drop, and the minimum, are
     strictly to the right. `lo = mid + 1`.
   - otherwise: `mid..hi` is ascending, so nothing right of `mid` is smaller than `nums[mid]`.
     The minimum is `mid` or to its left. `hi = mid` (keep `mid`!).
3. `lo == hi`: one candidate left. Return `nums[lo]`.

Termination: `mid` is rounded down, so `mid < hi` whenever `lo < hi`. Both `lo = mid + 1` and
`hi = mid` make the range strictly smaller, so the loop always ends.

## Walkthrough

`nums = [4, 5, 6, 7, 0, 1, 2]`

| lo | hi | mid | nums[mid] | nums[hi] | decision |
|----|----|-----|-----------|----------|----------|
| 0 | 6 | 3 | 7 | 2 | 7 > 2 → minimum is right of mid, `lo = 4` |
| 4 | 6 | 5 | 1 | 2 | 1 <= 2 → minimum is at mid or left, `hi = 5` |
| 4 | 5 | 4 | 0 | 1 | 0 <= 1 → `hi = 4` |
| 4 | 4 | | | | stop, return `nums[4] = 0` |

On an unrotated list such as `[11, 13, 15, 17]`, `nums[mid] > nums[hi]` is never true, so `hi`
keeps moving left until it reaches index 0.

## Complexity

- **Time:** O(log n). The range halves every iteration.
- **Space:** O(1).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| `min(nums)` / linear scan for the drop | O(n) | O(1) | Passes the tests here (a scan of a million numbers takes milliseconds), but it ignores the structure and is not an accepted interview answer |
| Binary search against `nums[hi]` (this one) | O(log n) | O(1) | |
| Binary search against `nums[0]`, with a special case for "not rotated" | O(log n) | O(1) | Works, but the extra case is easy to forget |

## Common mistakes

- Comparing `nums[mid]` with `nums[lo]` instead of `nums[hi]`. On a range that is already
  sorted, `nums[mid] >= nums[lo]` holds and the code walks right, away from the minimum
  (`[11, 13, 15, 17]`, `[1, 2]`).
- Writing `hi = mid - 1`. `mid` may be the minimum; dropping it loses the answer (`[3, 1, 2]`).
- Using `while lo <= hi` together with `hi = mid`: when `lo == hi` nothing changes and the loop
  never ends.
- Assuming there is always a drop. Rotation by zero is allowed.

## Pattern takeaway

**Binary search needs a half you can safely discard, not a sorted array.** Find one comparison
at `mid` that tells you which side the answer is on. When `mid` itself might be the answer, use
the boundary template: `while lo < hi`, `hi = mid`, `lo = mid + 1`.
