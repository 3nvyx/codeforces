# Explanation: 05. Top K Frequent Elements

## Intuition

Counting frequencies is one dictionary pass. The interesting part is selecting the k largest
counts without a full sort. The trick: frequencies are small integers. No value can appear more
than `n = len(nums)` times, so you can index a list *by frequency* and read it backwards. That is
bucket sort, and it is linear.

## Approach

1. `count = Counter(nums)`: value → frequency.
2. Create `buckets`, a list of `n + 1` empty lists. `buckets[f]` will hold the values that appear
   exactly `f` times.
3. For each `(value, freq)` in `count`, append `value` to `buckets[freq]`.
4. Walk `freq` from `n` down to `1`, appending each bucket's values to the result. Stop as soon as
   the result has `k` values.

## Walkthrough

`nums = [1, 1, 1, 2, 2, 3]`, `k = 2`

- `count = {1: 3, 2: 2, 3: 1}`
- buckets (index = frequency):

| index | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|-------|---|---|---|---|---|---|---|
| values | | `[3]` | `[2]` | `[1]` | | | |

- Read from the right: index 3 gives `1`, index 2 gives `2`. Two values collected → `[1, 2]`.

## Complexity

- **Time:** O(n). Counting is O(n), filling buckets is O(distinct values), and the backwards walk
  touches n + 1 buckets.
- **Space:** O(n) for the counter and the buckets.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| `Counter(nums).most_common(k)` | O(n log n)* | O(n) | One line; know it, but explain what it does |
| Sort distinct values by frequency | O(n log n) | O(n) | Simple and correct |
| Min-heap of size k (`heapq`) | O(n log k) | O(n) | Good when k is much smaller than n |
| Bucket sort | O(n) | O(n) | The reference |
| Quickselect on frequencies | O(n) average | O(n) | Harder to write correctly |

\* CPython's `most_common(k)` uses a heap for small k, so it is closer to O(n log k).

## Common mistakes

- Calling `nums.count(v)` inside a loop over the values: each call is O(n), giving O(n²).
- Making only `n` buckets. A value can appear `n` times, so you need index `n`: size `n + 1`.
- Sorting by value instead of by frequency, or returning frequencies instead of values.
- Returning a whole bucket when only part of the result is still missing. The uniqueness guarantee
  means this cannot overshoot here, but stopping exactly at `k` keeps the code honest.

## Pattern takeaway

**When the keys you sort by are integers in a small known range, index an array by the key instead
of comparing.** Counting sort and bucket sort beat O(n log n) because they never compare elements.
