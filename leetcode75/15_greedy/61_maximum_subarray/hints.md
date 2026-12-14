# Hints: 61. Maximum Subarray

Open one at a time (click in Markdown preview, or `./lc hint 61`).

<details>
<summary>Hint 1</summary>

Trying every start and every end is O(n²): about 5 billion sums for 100,000 numbers. Fix the
*end* instead. If you already knew the best sum of a subarray ending at index `j - 1`, how would
you get the best sum of a subarray ending at index `j`?

</details>

<details>
<summary>Hint 2</summary>

This is Kadane's algorithm. A subarray ending at `j` is either `nums[j]` alone or `nums[j]` glued
onto a subarray ending at `j - 1`. Gluing only helps when that earlier sum is positive: a negative
running sum is dead weight, so drop it and start again.

</details>

<details>
<summary>Hint 3</summary>

Keep two numbers: `cur` (best sum ending at the current index) and `best` (largest `cur` seen so
far). Start both at `nums[0]`, not at 0, so an all-negative list works. For each later `x`: set
`cur` to the larger of `x` and `cur + x`, then update `best`. Return `best`.

</details>
