# Hints: 01. Contains Duplicate

Open one at a time (click in Markdown preview, or `./lc hint 1`).

<details>
<summary>Hint 1</summary>

Comparing every pair works but is O(n²): with 100,000 numbers that is 5 billion comparisons.
What would let you answer "have I seen this value before?" without rescanning the list?

</details>

<details>
<summary>Hint 2</summary>

A `set` answers membership questions in O(1) on average. Walk the list once and remember what
you have seen.

</details>

<details>
<summary>Hint 3</summary>

For each number: if it is already in the set, return `True`; otherwise add it. If the loop
finishes, return `False`. (Shortcut: a set drops duplicates, so compare `len(set(nums))` with
`len(nums)`.)

</details>
