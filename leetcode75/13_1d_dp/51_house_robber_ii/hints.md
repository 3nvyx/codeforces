# Hints: 51. House Robber II

Open one at a time (click in Markdown preview, or `./lc hint 51`).

<details>
<summary>Hint 1</summary>

The only new restriction compared with the straight row is one pair: the first and the last
house cannot both be robbed. So in any valid plan, at least one of those two houses is left
alone. Can you use that to get rid of the circle?

</details>

<details>
<summary>Hint 2</summary>

If the last house is left alone, the remaining houses `0 .. n-2` behave like an ordinary row. If
the first house is left alone, houses `1 .. n-1` are an ordinary row. Solve the row problem
(House Robber I, a take-or-skip DP) on each of the two ranges.

</details>

<details>
<summary>Hint 3</summary>

Write a helper that solves the straight-row problem with two running values. Return
`max(helper(nums[:-1]), helper(nums[1:]))`. Handle a single house separately: both slices are
empty then, and the answer is that house's money.

</details>
