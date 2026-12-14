# Hints: 74. Missing Number

Open one at a time (click in Markdown preview, or `./lc hint 74`).

<details>
<summary>Hint 1</summary>

You know exactly which numbers *should* be there: `0, 1, ..., n`. So you have two collections
that are identical except for one element. Checking `i in nums` for every `i` is O(n²) on a
list. Is there a way to combine all the numbers of each collection into one value, so that the
difference between the two values reveals the odd one out?

</details>

<details>
<summary>Hint 2</summary>

XOR is the tool: `a ^ a == 0`, `a ^ 0 == a`, and the order of XORs does not matter. If you XOR
together everything in `0..n` and everything in `nums`, each present number appears twice and
cancels itself. (The same idea works with sums: expected total minus actual total.)

</details>

<details>
<summary>Hint 3</summary>

Start an accumulator at `n` (that is, `len(nums)`). Loop over `nums` with indices: XOR both the
index `i` and the value `nums[i]` into the accumulator. The indices supply `0..n-1`, the
starting value supplies `n`, and the values cancel all but one of them. What is left is the
missing number.

</details>
