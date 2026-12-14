# Hints: 08. Longest Consecutive Sequence

Open one at a time (click in Markdown preview, or `./lc hint 8`).

<details>
<summary>Hint 1</summary>

Sorting makes this easy but costs O(n log n). To stay at O(n) you need a way to ask "is `x + 1`
present?" instantly, for any `x`.

</details>

<details>
<summary>Hint 2</summary>

Put all the numbers in a set. From any number you can now walk upwards (`x + 1`, `x + 2`, ...)
while the next value exists. The danger: if you start such a walk from **every** number, a long
run gets re-walked from each of its members, which is O(n²). From which numbers is it actually
worth starting?

</details>

<details>
<summary>Hint 3</summary>

Only start counting at the **beginning** of a run: a number `x` where `x - 1` is not in the set.
From there, count upwards while the next number is in the set, and keep the best length. Loop over
the set, not the original list, so repeated values do not trigger the same walk twice.

</details>
