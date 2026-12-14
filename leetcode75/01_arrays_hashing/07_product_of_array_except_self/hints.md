# Hints: 07. Product of Array Except Self

Open one at a time (click in Markdown preview, or `./lc hint 7`).

<details>
<summary>Hint 1</summary>

"Everything except `nums[i]`" splits into two independent pieces: everything to the **left** of
`i`, and everything to the **right** of `i`. `answer[i]` is the product of those two pieces.

</details>

<details>
<summary>Hint 2</summary>

Running products. A prefix array (`prefix[i]` = product of `nums[0..i-1]`) can be filled left to
right in one pass, because each entry is the previous entry times one more number. A suffix array
works the same way from the right. Then `answer[i] = prefix[i] * suffix[i]`.

</details>

<details>
<summary>Hint 3</summary>

For O(1) extra space, skip the separate arrays. First pass, left to right: write the running
product of everything left of `i` into `answer[i]`, then fold `nums[i]` into the running product.
Second pass, right to left: multiply `answer[i]` by a running product of everything right of `i`,
then fold `nums[i]` into that one. Both running products start at 1.

</details>
