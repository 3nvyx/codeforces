# Hints: 17. Find Minimum in Rotated Sorted Array

Open one at a time (click in Markdown preview, or `./lc hint 17`).

<details>
<summary>Hint 1</summary>

A rotated sorted list is two ascending runs glued together, and every value in the first run is
larger than every value in the second. The minimum is the first element of the second run, the
only place where the values drop. Pick any index `mid`: can you tell which run it is in by
comparing `nums[mid]` with just one other element?

</details>

<details>
<summary>Hint 2</summary>

Binary search, comparing `nums[mid]` with the **last** element of the current range,
`nums[hi]`. If `nums[mid] > nums[hi]`, the drop lies somewhere to the right of `mid`. Otherwise
the stretch from `mid` to `hi` is ascending, so the minimum is at `mid` or to its left.

</details>

<details>
<summary>Hint 3</summary>

`lo = 0`, `hi = n - 1`. While `lo < hi`: `mid = (lo + hi) // 2`. If `nums[mid] > nums[hi]`, set
`lo = mid + 1` (`mid` itself cannot be the minimum). Otherwise set `hi = mid` (keep `mid`, it
may be the minimum). When `lo == hi` that index holds the minimum: return `nums[lo]`.

</details>
