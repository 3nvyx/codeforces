# Hints: 73. Reverse Bits

Open one at a time (click in Markdown preview, or `./lc hint 73`).

<details>
<summary>Hint 1</summary>

Think of reversing a string by popping characters off the end of one and appending them to
another. The last bit of `n` must become the first bit of the answer, the second-to-last
becomes the second, and so on. Which bit of `n` is easiest to read, and how do you "append" a
bit to a number?

</details>

<details>
<summary>Hint 2</summary>

`n & 1` reads the lowest bit and `n >>= 1` removes it. `result << 1` shifts everything in the
result up to make room, and `| bit` drops a bit into the freed lowest position. The crucial
detail: do this a fixed 32 times, because the leading zeros of `n` count too.

</details>

<details>
<summary>Hint 3</summary>

Start with `result = 0`. Repeat exactly 32 times: `result = (result << 1) | (n & 1)`, then
`n >>= 1`. Return `result`. Do not stop early when `n` becomes 0: the remaining rounds are what
push the bits you already copied up to their final high positions.

</details>
