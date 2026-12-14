# Explanation: 67. Meeting Rooms II

## Intuition

**Rooms needed = the largest number of meetings in progress at the same moment.**

- You cannot do with fewer: at the busiest moment, each of those meetings is in its own room.
- You never need more: hand out rooms in start order, and only open a new room when every
  existing room is busy. At that moment the number in progress is (rooms so far + 1), so the
  room count never exceeds the busiest moment.

So the task is to find the peak of "meetings in progress". That count changes only at events: a
start adds one, an end subtracts one. Notice that it does not matter *which* meeting ends, only
that one does. That is why the starts and the ends can be sorted independently.

One detail decides touching meetings: when an end and a start share the same time, handle the
end first. The room is free at that instant, so `[0, 5]` and `[5, 10]` need one room, not two.

## Approach

1. `starts` = all start times, sorted. `ends` = all end times, sorted.
2. Walk through `starts`. For each start time `s`:
   - while the earliest unprocessed end is `<= s`, one meeting has finished: `in_progress -= 1`
     and move to the next end;
   - `in_progress += 1` for the meeting that starts now;
   - `busiest = max(busiest, in_progress)`.
3. Return `busiest`.

The inner `while` cannot run past the end of `ends`: the meeting starting at `s` has its own
end somewhere in that list, and it is greater than `s`.

## Walkthrough

`intervals = [[0, 30], [5, 10], [15, 20]]`

`starts = [0, 5, 15]`, `ends = [10, 20, 30]`

| start | ends processed first (`<= start`) | in_progress | busiest |
|-------|-----------------------------------|-------------|---------|
| 0     | none (10 > 0)                     | 1           | 1       |
| 5     | none (10 > 5)                     | 2           | 2       |
| 15    | 10 → count drops to 1             | 2           | 2       |

Answer: 2.

## Complexity

- **Time:** O(n log n) for the two sorts; the walk is O(n) because each pointer only moves
  forward.
- **Space:** O(n) for the two sorted lists.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| For each meeting, count how many others are running when it starts | O(n²) | O(1) | Times out at 50,000 meetings |
| Sort by start; keep a plain list of room end times and scan it for a free room | O(n · rooms) | O(rooms) | Quadratic when many meetings overlap |
| Sort by start; min-heap of end times; reuse the room that frees first, else push | O(n log n) | O(n) | Equally standard; the heap's final size is the answer |
| One sorted list of events `(time, -1 or +1)`, running sum | O(n log n) | O(n) | With `-1` for ends, ties sort ends first automatically |
| Sorted starts vs. sorted ends (this one) | O(n log n) | O(n) | |

## Common mistakes

- Handling a start before an end at the same time (or writing `ends[j] < start`). Back-to-back
  meetings then look like an overlap and the answer comes out one too high.
- Counting how many pairs of meetings clash. In `[[1, 10], [2, 3], [4, 5], [6, 7]]` three pairs
  clash but two rooms are enough.
- In the heap version, popping only when the *most recently added* meeting has ended. The room
  to reuse is the one that frees up earliest, which is why it must be a min-heap of end times.
- Sorting the pairs by start and then only comparing neighbours, as in Meeting Rooms I. A long
  early meeting can overlap many later ones.

## Pattern takeaway

**"How many at once?" → turn intervals into +1 / -1 events and track the running total.** This
sweep-line idea also answers "busiest time", "maximum overlap" and "minimum platforms"
questions. Decide the tie rule (end before start, or the reverse) from the statement.
