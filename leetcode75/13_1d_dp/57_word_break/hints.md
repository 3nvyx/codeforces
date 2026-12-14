# Hints: 57. Word Break

Open one at a time (click in Markdown preview, or `./lc hint 57`).

<details>
<summary>Hint 1</summary>

Always taking the longest (or the shortest) matching word can paint you into a corner: with
`"cars"` and `["car", "ca", "rs"]` the longest match `"car"` leaves `"s"`. So every matching
word has to be considered. But notice that what happens **after** a cut depends only on where
the cut is, not on how you got there. How many different cut positions are there?

</details>

<details>
<summary>Hint 2</summary>

Define one yes/no answer per position: can the prefix `s[:i]` be split into dictionary words?
There are only `len(s) + 1` such questions. Answer them from short prefixes to long ones
(dynamic programming), or recurse with memoization on the position.

</details>

<details>
<summary>Hint 3</summary>

Make a list `breakable` of `len(s) + 1` booleans with `breakable[0] = True` (the empty prefix).
For each `end` from 1 to `len(s)`: look for a dictionary word `w` such that `s` has `w` ending
exactly at `end` and `breakable[end - len(w)]` is `True`; if one exists, set `breakable[end] =
True`. The answer is `breakable[len(s)]`.

</details>
