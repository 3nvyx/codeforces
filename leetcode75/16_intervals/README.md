# 16 · Intervals

## The pattern

An interval is a pair `[start, end]`. Almost every interval problem becomes easy after one move:
**sort** (by start, or by end), then sweep once and compare each interval only with the one you
are currently holding. Sorting guarantees that anything able to overlap the current interval
shows up next, so no pair has to be checked twice.

Two decisions shape the code:

1. **Does touching count as overlapping?** `[1, 4]` and `[4, 5]` share only the point 4. Merge
   problems treat that as overlap (`<=`); scheduling problems do not (`<`), because one meeting
   can start the moment another ends. Read the statement, then pick the comparison.
2. **Sort by start or by end?** By start when you build merged blocks; by end when you want to
   keep as many intervals as possible (the one that finishes first leaves the most room).

## Reach for it when

- the input is a list of ranges, meetings, bookings or segments
- the question is about overlap: merge them, count conflicts, remove the fewest, find the
  busiest moment
- a brute force compares every pair (O(n²)) and n goes up to 10⁴ or 10⁵

## Templates

```python
# 0. Overlap test for a = [a0, a1] and b = [b0, b1]
a0 <= b1 and b0 <= a1          # touching counts as overlap (merging)
a0 < b1 and b0 < a1            # touching is fine (scheduling)

# 1. Merge: sort by start, grow the last block
intervals.sort()
merged = []
for start, end in intervals:
    if merged and start <= merged[-1][1]:
        merged[-1][1] = max(merged[-1][1], end)     # max: the new one may be swallowed
    else:
        merged.append([start, end])

# 2. Keep as many as possible: sort by end, take whatever starts after the last kept end
intervals.sort(key=lambda iv: iv[1])
kept, last_end = 0, float("-inf")
for start, end in intervals:
    if start >= last_end:
        kept += 1
        last_end = end

# 3. Busiest moment: walk sorted starts against sorted ends
starts = sorted(s for s, _ in intervals)
ends = sorted(e for _, e in intervals)
active = busiest = j = 0
for s in starts:
    while ends[j] <= s:        # everything that finished by time s
        active -= 1
        j += 1
    active += 1
    busiest = max(busiest, active)

# 4. Same thing with a min-heap of end times
import heapq
heap = []                      # end times of meetings in progress
for start, end in sorted(intervals):
    if heap and heap[0] <= start:
        heapq.heapreplace(heap, end)    # reuse the room that frees up first
    else:
        heapq.heappush(heap, end)
rooms = len(heap)
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 63 | Insert Interval | 57 | Medium | already sorted: before / overlapping / after |
| 64 | Merge Intervals | 56 | Medium | sort by start, grow the last block |
| 65 | Non-overlapping Intervals | 435 | Medium | sort by end, keep the earliest finisher |
| 66 | Meeting Rooms | 252 | Easy | sort by start, compare neighbours |
| 67 | Meeting Rooms II | 253 | Medium | busiest moment: sorted starts vs sorted ends |

## Python tools worth knowing cold

- `intervals.sort()` sorts lists of pairs by start, then by end
- `intervals.sort(key=lambda iv: iv[1])` sorts by end
- `for start, end in intervals:` unpacks each pair
- `heapq.heappush`, `heapq.heappop`, `heapq.heapreplace`; `heap[0]` is the smallest item
- `float("-inf")` as "no previous interval yet"
