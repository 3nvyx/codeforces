# Hints: 66. Meeting Rooms

Open one at a time (click in Markdown preview, or `./lc hint 66`).

<details>
<summary>Hint 1</summary>

Comparing every pair of meetings works but is O(n²). If you wrote the meetings into a calendar
in the order they start, which meetings would you actually need to compare with each other?

</details>

<details>
<summary>Hint 2</summary>

Sort by start time. After sorting, if any two meetings clash, then some pair of *neighbours* in
the sorted list clashes too. So one pass over adjacent pairs is enough.

</details>

<details>
<summary>Hint 3</summary>

Sort the list. For each meeting from the second one on, compare its start with the previous
meeting's end: if `start < previous_end`, return `False`. Use strict `<`, because a meeting may
begin exactly when the previous one ends. If the loop finishes, return `True` (this also covers
the empty list).

</details>
