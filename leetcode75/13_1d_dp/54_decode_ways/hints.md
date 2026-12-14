# Hints: 54. Decode Ways

Open one at a time (click in Markdown preview, or `./lc hint 54`).

<details>
<summary>Hint 1</summary>

Look only at the **first piece** you cut off. It is either one digit or two digits, and each
choice is allowed only under certain conditions. After cutting it off, what remains is the same
problem on a shorter string. Which answers would you need to already know?

</details>

<details>
<summary>Hint 2</summary>

Let `ways(i)` be the number of ways to decode the first `i` characters. The last piece is either
the single digit `s[i-1]` (valid when it is not `0`) or the two digits `s[i-2..i-1]` (valid when
they form a number from 10 to 26). So `ways(i)` is the sum of `ways(i-1)` and `ways(i-2)`, each
included only when its piece is valid. It is Climbing Stairs with conditions on each step.

</details>

<details>
<summary>Hint 3</summary>

Start with `ways(0) = 1` (the empty string has one decoding: no pieces). Go through the string
left to right keeping only the last two values. For each position compute a new value starting
at 0; add the previous value if the current digit is not `"0"`; add the value before that if the
previous and current digit together are between `"10"` and `"26"`. Shift and continue. The final
value is the answer (it becomes 0 by itself when the string is undecodable).

</details>
