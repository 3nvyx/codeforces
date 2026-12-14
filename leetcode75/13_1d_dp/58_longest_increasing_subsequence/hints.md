# Hints: 58. Longest Increasing Subsequence

Open one at a time (click in Markdown preview, or `./lc hint 58`).

<details>
<summary>Hint 1</summary>

There are 2ⁿ subsequences, so listing them is hopeless. Narrow the question: instead of "the
longest increasing subsequence anywhere", ask "the longest increasing subsequence that **ends
exactly at index `i`**". If you knew that number for every earlier index, could you work it out
for index `i`?

</details>

<details>
<summary>Hint 2</summary>

Dynamic programming: `longest[i]` = length of the longest increasing subsequence ending at
`nums[i]`. Such a subsequence is `nums[i]` alone, or it extends one that ends at an earlier
index `j` with `nums[j] < nums[i]`. That gives an O(n²) double loop, which is fast enough here.
(There is also an O(n log n) method based on binary search; see the explanation afterwards.)

</details>

<details>
<summary>Hint 3</summary>

Start with `longest = [1] * n`. For each `i` from left to right, look at every `j < i`; whenever
`nums[j] < nums[i]`, set `longest[i] = max(longest[i], longest[j] + 1)`. The answer is the
maximum value in `longest`, not necessarily the last entry, because the best subsequence can
end anywhere.

</details>
