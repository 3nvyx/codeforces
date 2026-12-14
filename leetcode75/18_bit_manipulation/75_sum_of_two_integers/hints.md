# Hints: 75. Sum of Two Integers

Open one at a time (click in Markdown preview, or `./lc hint 75`).

<details>
<summary>Hint 1</summary>

Add two binary numbers by hand, column by column, the way you learned for decimal. In one
column, when is the digit you write down a 1? And when does the column send a carry to the
next one? Each of those two answers is a single bit operator applied to the whole numbers at
once.

</details>

<details>
<summary>Hint 2</summary>

`a ^ b` is the sum of every column with the carries ignored. `a & b` marks the columns that
produce a carry, and `<< 1` moves those carries to the column where they belong. The true sum
is "(a ^ b) plus the shifted carries", which is the same problem again with new numbers, so
repeat until there is no carry left. Python catch: with negative numbers the carry can travel
left forever, because Python integers never run out of bits. Keep everything inside 32 bits
with `& 0xFFFFFFFF`.

</details>

<details>
<summary>Hint 3</summary>

Loop while `b` is not 0: compute `carry = (a & b) << 1`; set `a = (a ^ b) & 0xFFFFFFFF`; set
`b = carry & 0xFFFFFFFF`. When the loop ends, `a` holds the answer as a 32-bit pattern. If
`a <= 0x7FFFFFFF` it is a normal non-negative number: return it. Otherwise the top bit is set
and the pattern means a negative number: return `~(a ^ 0xFFFFFFFF)`, which turns the 32-bit
pattern back into a negative Python integer.

</details>
