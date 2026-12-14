# Hints: 65. Non-overlapping Intervals

Open one at a time (click in Markdown preview, or `./lc hint 65`).

<details>
<summary>Hint 1</summary>

Flip the question: removing as few as possible is the same as *keeping* as many as possible.
The answer is `len(intervals)` minus the size of the largest set of intervals that do not
overlap. Now think about which interval is the safest one to keep first.

</details>

<details>
<summary>Hint 2</summary>

Greedy by end time. The interval that finishes earliest leaves the most room for everything
else, so keeping it can never be a mistake. Sorting by start and keeping the first one is a
trap: a long early interval like `[1, 100]` blocks everything.

</details>

<details>
<summary>Hint 3</summary>

Sort by end. Remember the end of the last interval you kept (start with minus infinity). For
each interval in order: if its start is `>=` that end, keep it and update the end; otherwise it
overlaps something you kept, so skip it. Return the total count minus the number kept.

</details>
