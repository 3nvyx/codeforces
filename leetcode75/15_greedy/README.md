# 15 · Greedy

## The pattern

Make the choice that looks best right now, never go back on it, and carry forward only a tiny
summary of the past (usually one or two numbers). The code is a single O(n) pass. The hard part
is the argument that the local choice can never hurt the final answer.

## Reach for it when

- a DP works, but each step only needs "the best so far" (a running max, a farthest reach)
- you can argue by exchange: "any optimal answer can be changed to include my choice without
  getting worse"
- the question asks for one optimum or a yes/no, not for every possible way
- sorting by one key (end time, deadline) makes the right pick obvious (see 16 · Intervals)

Before trusting a greedy idea, attack it with small nasty inputs: all negatives, zeros, ties, a
single element. If you cannot break it and you can say *why* in one sentence, it is probably right.

## Templates

```python
# 1. Kadane: best "something ending here" = extend the past, or start fresh
best = cur = nums[0]
for x in nums[1:]:
    cur = max(x, cur + x)
    best = max(best, cur)

# 2. Farthest reach: sweep left to right, track how far you can get
farthest = 0
for i, jump in enumerate(nums):
    if i > farthest:
        return False              # a gap you cannot cross
    farthest = max(farthest, i + jump)
return True

# 3. Sort, then take greedily (the interval-scheduling shape)
items.sort(key=lambda it: it[1])          # earliest finish first
taken, last_end = 0, float("-inf")
for start, end in items:
    if start >= last_end:
        taken += 1
        last_end = end
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 61 | Maximum Subarray | 53 | Medium | Kadane: drop a running sum once it goes negative |
| 62 | Jump Game | 55 | Medium | track the farthest reachable index |

## Python tools worth knowing cold

- `max(a, b)` / `min(a, b)` on running values; start from `nums[0]` or `float("-inf")`, not `0`
- `enumerate(nums)` when you need index and value together
- `list.sort(key=...)` and `sorted(..., key=...)` for "sort, then sweep" greedies
- `itertools.accumulate(nums)` for prefix sums when you want to sanity-check a greedy
