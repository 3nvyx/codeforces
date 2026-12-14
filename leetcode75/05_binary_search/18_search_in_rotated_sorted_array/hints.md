# Hints: 18. Search in Rotated Sorted Array

Open one at a time (click in Markdown preview, or `./lc hint 18`).

<details>
<summary>Hint 1</summary>

Ordinary binary search works because the whole range is sorted. Here it is not, but cut the
range at any `mid` and look at the two halves: the single drop can only be inside one of them.
What does that tell you about the other half?

</details>

<details>
<summary>Hint 2</summary>

At least one of the halves `lo..mid` and `mid..hi` is fully sorted, and you can tell which by
comparing `nums[lo]` with `nums[mid]`. In a sorted half you know exactly which values it can
contain (everything between its two ends), so you can decide for certain whether `target` is in
there. If it is not, it must be in the other half.

</details>

<details>
<summary>Hint 3</summary>

`while lo <= hi`: compute `mid`; if `nums[mid] == target` return `mid`. If
`nums[lo] <= nums[mid]` the left half is sorted: when `nums[lo] <= target < nums[mid]` continue
left (`hi = mid - 1`), otherwise continue right (`lo = mid + 1`). Else the right half is
sorted: when `nums[mid] < target <= nums[hi]` continue right, otherwise continue left. If the
loop ends, return `-1`. Mind the `<=` in `nums[lo] <= nums[mid]`: `lo` and `mid` can be the
same index.

</details>
