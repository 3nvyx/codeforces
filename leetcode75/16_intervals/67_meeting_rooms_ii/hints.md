# Hints: 67. Meeting Rooms II

Open one at a time (click in Markdown preview, or `./lc hint 67`).

<details>
<summary>Hint 1</summary>

The number of rooms you need is the largest number of meetings that are in progress at the same
moment. You do not have to decide which meeting goes in which room, only find that busiest
moment. When does the number of meetings in progress change?

</details>

<details>
<summary>Hint 2</summary>

It changes only at a start (+1) or an end (-1). Process these events in time order, with ends
before starts when the times are equal (a room that frees up at 5 can be reused at 5). Two
common ways to do it: sort the start times and the end times separately and walk them with two
pointers, or sort by start and keep a min-heap of end times.

</details>

<details>
<summary>Hint 3</summary>

Two-pointer version: make a sorted list of all starts and a sorted list of all ends. Walk the
starts in order. Before counting a start, advance through the ends list past every end that is
`<=` this start, subtracting one from the running count for each. Then add one for the start
and record the maximum the count ever reaches. Heap version: sort by start; if the smallest end
in the heap is `<=` the current start, replace it with the current end, otherwise push; the
answer is the heap's final size.

</details>
