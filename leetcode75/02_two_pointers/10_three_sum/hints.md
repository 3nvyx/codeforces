# Hints: 10. 3Sum

Open one at a time (click in Markdown preview, or `./lc hint 10`).

<details>
<summary>Hint 1</summary>

Three nested loops try every triplet: O(n³), far too slow for 3,000 numbers, and you would
still have to remove duplicates afterwards. Notice that once you fix the first number `a`, what
remains is a smaller, familiar problem: find two other numbers that add up to `-a`.

</details>

<details>
<summary>Hint 2</summary>

Sort the list first. In a sorted list, "find a pair with a given sum" takes one pass with two
pointers, one at each end: a sum that is too small means move the left pointer up, too large
means move the right pointer down. Sorting also puts equal values next to each other, which
makes duplicates easy to skip.

</details>

<details>
<summary>Hint 3</summary>

Sort. For each index `i` (skip it when `nums[i]` equals `nums[i - 1]`, and stop as soon as
`nums[i] > 0`): set `lo = i + 1`, `hi = n - 1`. While `lo < hi`, look at
`nums[i] + nums[lo] + nums[hi]`: negative → `lo += 1`; positive → `hi -= 1`; zero → record the
triplet, move both pointers, then keep advancing `lo` while it sits on the same value as before.

</details>
