# Explanation: 18. Search in Rotated Sorted Array

## Intuition

A rotated sorted list has exactly one drop. Cut any range at `mid`: the drop is in the left
half or in the right half, never both. So **at least one half is perfectly sorted**.

A sorted half is easy to reason about: it contains exactly the values between its first and
last element. Check whether `target` falls in that interval. If yes, search that half. If no,
the target can only be in the other half. Either way half the range is gone, with certainty.

## Approach

1. `lo = 0`, `hi = n - 1`.
2. While `lo <= hi`, let `mid = (lo + hi) // 2`:
   - `nums[mid] == target` → return `mid`.
   - If `nums[lo] <= nums[mid]`, the left half `lo..mid` is sorted:
     - `nums[lo] <= target < nums[mid]` → target is inside it: `hi = mid - 1`;
     - otherwise → `lo = mid + 1`.
   - Else the right half `mid..hi` is sorted:
     - `nums[mid] < target <= nums[hi]` → target is inside it: `lo = mid + 1`;
     - otherwise → `hi = mid - 1`.
3. Range empty → return `-1`.

How to tell which half is sorted: if `nums[lo] <= nums[mid]`, there is no drop between `lo` and
`mid` (a drop would make `nums[mid]` smaller than `nums[lo]`, since everything after the drop is
smaller than everything before it). If instead `nums[lo] > nums[mid]`, the drop is on the left,
so the right half is clean.

## Walkthrough

`nums = [4, 5, 6, 7, 0, 1, 2]`, `target = 0`

| lo | hi | mid | nums[mid] | sorted half | target inside it? | move |
|----|----|-----|-----------|-------------|-------------------|------|
| 0 | 6 | 3 | 7 | left: 4..7 | is 4 <= 0 < 7? no | `lo = 4` |
| 4 | 6 | 5 | 1 | left: 0..1 | is 0 <= 0 < 1? yes | `hi = 4` |
| 4 | 4 | 4 | 0 | | found | return 4 |

`nums = [3, 1]`, `target = 1` (the case that catches a missing `=`)

| lo | hi | mid | nums[mid] | sorted half | target inside it? | move |
|----|----|-----|-----------|-------------|-------------------|------|
| 0 | 1 | 0 | 3 | left: just `[3]` (3 <= 3) | is 3 <= 1 < 3? no | `lo = 1` |
| 1 | 1 | 1 | 1 | | found | return 1 |

## Complexity

- **Time:** O(log n). The range halves every iteration.
- **Space:** O(1).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| `nums.index(target)` / linear scan | O(n) | O(1) | Passes the tests here (too fast to catch), but it is not the O(log n) answer the problem asks for |
| Find the minimum's index first (problem 17), then ordinary binary search in the correct run | O(log n) | O(1) | Two simple searches instead of one tricky one; a perfectly good answer |
| One pass, decide by the sorted half (this one) | O(log n) | O(1) | |

## Common mistakes

- `nums[lo] < nums[mid]` without the `=`. When the range has two elements, `lo == mid`; the
  left "half" is a single element and must count as sorted. `[3, 1]` with target 1 returns -1.
- Getting the strict/non-strict ends wrong. `nums[mid]` has already been ruled out, so the
  interval is half-open on the `mid` side: `nums[lo] <= target < nums[mid]` and
  `nums[mid] < target <= nums[hi]`.
- Checking only one end, for example `if target < nums[mid]: go left`. In a rotated list smaller
  values can also be on the right.
- Mixing templates: `while lo < hi` with `hi = mid - 1` skips candidates. Here the interval is
  closed, so use `while lo <= hi` with `mid ± 1`.

## Pattern takeaway

**When the data is "almost sorted", find the part that is still sorted and reason from there.**
Binary search only requires that one comparison at `mid` lets you discard half the range with
certainty.
