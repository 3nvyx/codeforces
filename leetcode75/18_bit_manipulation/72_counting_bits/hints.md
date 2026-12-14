# Hints: 72. Counting Bits

Open one at a time (click in Markdown preview, or `./lc hint 72`).

<details>
<summary>Hint 1</summary>

Write out the binary forms of 0 to 8 and their bit counts. Compare each number with the number
you get by deleting its last binary digit (for example 6 = `110` and 3 = `11`, or 7 = `111` and
3 = `11`). How do their counts differ?

</details>

<details>
<summary>Hint 2</summary>

Dynamic programming on the bits. Deleting the last binary digit of `i` gives `i >> 1`, a
smaller number whose answer you already have. The deleted digit is `i & 1`.

</details>

<details>
<summary>Hint 3</summary>

Create `ans` as `n + 1` zeros. For `i` from 1 to `n`, set `ans[i] = ans[i >> 1] + (i & 1)`.
Return `ans`. (An equivalent recurrence: `ans[i] = ans[i & (i - 1)] + 1`, since `i & (i - 1)`
is `i` with one 1 bit removed.)

</details>
