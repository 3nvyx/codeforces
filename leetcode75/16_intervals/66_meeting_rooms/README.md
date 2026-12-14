# 66. Meeting Rooms

**LeetCode 252** · Easy · Intervals

*This is a LeetCode Premium problem, so the full interface is spelled out here.*

## Problem

You are given a list of meetings. Each meeting is a pair `[start, end]` of integer times, with
`start < end`. The list is in no particular order.

One person wants to attend every meeting, and can only be in one meeting at a time. Return
`True` if that is possible, meaning no two meetings overlap, and `False` if at least two
meetings clash.

Rules for what counts as a clash:

- Two meetings clash when there is a stretch of time that belongs to both, for example `[0, 5]`
  and `[4, 10]`, or `[1, 10]` and `[2, 3]`, or two identical meetings.
- Meetings that only touch do **not** clash: `[0, 5]` and `[5, 10]` are fine, because the first
  ends at the moment the second begins.
- With no meetings at all (an empty list) the answer is `True`. The same goes for a single
  meeting.

### Interface

```python
class Solution:
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
```

- `intervals`: a list of `[start, end]` pairs, possibly empty.
- Return a `bool`. You may reorder or modify `intervals` if you want.

## Examples

```
Input:  intervals = [[0, 30], [5, 10], [15, 20]]
Output: False         # [0, 30] clashes with both of the others
```

```
Input:  intervals = [[7, 10], [2, 4]]
Output: True          # 2-4, then 7-10
```

```
Input:  intervals = [[0, 5], [5, 10]]
Output: True          # touching is allowed
```

```
Input:  intervals = []
Output: True          # nothing to attend
```

## Constraints

- `0 <= len(intervals) <= 50_000` (LeetCode stops at 10,000; this kit goes higher so that
  comparing every pair really times out)
- `intervals[i] = [start, end]` with `0 <= start < end <= 1_000_000`

## Your task

Fill in `Solution.canAttendMeetings` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 66
```

Stuck? Go in this order: `./lc hint 66` → `explanation.md` → `reference.py`.
