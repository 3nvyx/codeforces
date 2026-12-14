# Hints: 71. Number of 1 Bits

Open one at a time (click in Markdown preview, or `./lc hint 71`).

<details>
<summary>Hint 1</summary>

You can inspect the bits one at a time without converting to a string. Which operation tells
you whether the lowest bit of `n` is 1, and which operation throws the lowest bit away so the
next one takes its place?

</details>

<details>
<summary>Hint 2</summary>

`n & 1` is the lowest bit and `n >>= 1` drops it. Looping until `n` is 0 counts the 1s in at
most 32 steps. There is also a trick that jumps straight from one 1 bit to the next:
`n & (n - 1)` is `n` with its lowest 1 bit turned off.

</details>

<details>
<summary>Hint 3</summary>

Keep a counter. While `n` is not zero, replace `n` with `n & (n - 1)` and add one to the
counter. Each round removes exactly one 1 bit, so the counter ends up equal to the number of
1 bits. Return it.

</details>
