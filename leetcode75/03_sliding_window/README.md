# 03 · Sliding Window

## The pattern

A window is a contiguous stretch `s[left..right]` of an array or string. Instead of examining
every stretch from scratch (O(n²) of them), slide one window across the input: the right edge
moves forward one element at a time, the left edge moves forward only when the window breaks a
rule. Keep a small summary of what is inside (a count per character, a set, a running minimum)
and update it as elements enter and leave. Each element enters once and leaves at most once, so
the whole scan is O(n).

It works when validity is *monotonic*: growing the window can only push it one way (towards
invalid, or towards valid), so the left edge never needs to move back.

## Reach for it when

- the answer is a contiguous subarray or substring: "longest / shortest / best stretch that…"
- the condition can be maintained incrementally when one element is added or removed
- you catch yourself writing two nested loops over `(start, end)`

## Templates

```python
# 1. Longest window that satisfies a rule: grow right, shrink left while the rule is broken
left = 0
best = 0
for right, x in enumerate(a):
    add(x)                           # x enters the window
    while not valid():
        remove(a[left])              # leftmost element leaves
        left += 1
    best = max(best, right - left + 1)

# 2. Shortest window that satisfies a rule: grow until valid, then shrink while still valid
left = 0
best = float("inf")
for right, x in enumerate(a):
    add(x)
    while valid():
        best = min(best, right - left + 1)
        remove(a[left])
        left += 1

# 3. Fixed-size window of length k
window_sum = sum(a[:k])
best = window_sum
for right in range(k, len(a)):
    window_sum += a[right] - a[right - k]     # one enters, one leaves
    best = max(best, window_sum)

# 4. "Best earlier element" (a window that only remembers its best left edge)
lowest = a[0]
best = 0
for x in a:
    lowest = min(lowest, x)
    best = max(best, x - lowest)
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 12 | Best Time to Buy and Sell Stock | 121 | Easy | remember the lowest price so far |
| 13 | Longest Substring Without Repeating Characters | 3 | Medium | on a repeat, jump `left` past the earlier copy |
| 14 | Longest Repeating Character Replacement | 424 | Medium | valid while `length - most common count <= k` |
| 15 | Minimum Window Substring | 76 | Hard | count what is still missing; shrink while nothing is |

## Python tools worth knowing cold

- `collections.Counter(t)` and `collections.defaultdict(int)` for per-character counts
- `d[ch] = d.get(ch, 0) + 1` when you want a plain dict
- `for right, ch in enumerate(s):` gives index and element together
- window length is `right - left + 1`
- `float("inf")` as the starting value for a minimum
- slicing `s[i:j]` copies the characters: fine once for the answer, too slow inside the loop
