# 67. Meeting Rooms II

**LeetCode 253** · Medium · Intervals

*This is a LeetCode Premium problem, so the full interface is spelled out here.*

## Problem

You are given a list of meetings. Each meeting is a pair `[start, end]` of integer times, with
`start < end`. The list is in no particular order.

Every meeting needs a room for its whole duration, and a room can host only one meeting at a
time. Return the smallest number of rooms that is enough to hold all the meetings.

Rules:

- A room is free again at the exact moment its meeting ends. So `[0, 5]` and `[5, 10]` can use
  the same room: touching meetings do not need two rooms.
- Meetings that share a stretch of time need different rooms. Identical meetings count
  separately: three copies of `[1, 2]` need three rooms.
- There is always at least one meeting, so the answer is at least `1`.

### Interface

```python
class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
```

- `intervals`: a non-empty list of `[start, end]` pairs.
- Return an `int`: the minimum number of rooms. You may reorder or modify `intervals`.

## Examples

```
Input:  intervals = [[0, 30], [5, 10], [15, 20]]
Output: 2             # [0, 30] holds one room; [5, 10] and [15, 20] take turns in a second
```

```
Input:  intervals = [[7, 10], [2, 4]]
Output: 1             # they never overlap
```

```
Input:  intervals = [[0, 5], [5, 10]]
Output: 1             # the second starts exactly when the first ends
```

```
Input:  intervals = [[1, 5], [2, 6], [3, 7], [4, 8]]
Output: 4             # all four are running between time 4 and 5
```

## Constraints

- `1 <= len(intervals) <= 50_000` (LeetCode stops at 10,000; this kit goes higher so that
  quadratic solutions really time out)
- `intervals[i] = [start, end]` with `0 <= start < end <= 1_000_000`

## Your task

Fill in `Solution.minMeetingRooms` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 67
```

Stuck? Go in this order: `./lc hint 67` → `explanation.md` → `reference.py`.
