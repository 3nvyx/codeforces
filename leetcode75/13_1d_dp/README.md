# 13 · 1-D Dynamic Programming

## The pattern

Dynamic programming (DP) is recursion that does not repeat itself. You describe the answer to a
problem in terms of answers to **smaller versions of the same problem**, notice that only a small
number of distinct smaller versions exist, and compute each of them once.

"1-D" means one number identifies a subproblem: a position in the input (`i`), a remaining
amount, a prefix length. The table of answers is a single list.

The recipe, every time:

1. **State**: say in words what `dp[i]` means ("most money from the first `i` houses").
2. **Recurrence**: look at the *last decision* (take or skip, which coin, where the last word
   starts) and express `dp[i]` through earlier entries.
3. **Base cases**: the smallest subproblems, usually `dp[0]`.
4. **Order**: fill so that everything a cell reads is already filled.
5. **Answer**: `dp[n]`, `dp[-1]` or `max(dp)`: know which.
6. **Shrink** (optional): if the recurrence reads only the last one or two cells, keep
   variables instead of a list.

## Reach for it when

- the question asks for a **count** of ways, a **minimum / maximum**, or a **yes/no** over an
  exponential number of possibilities
- a brute-force recursion would work but keeps solving the same sub-inputs
- greedy is tempting and a small counterexample breaks it (`coins = [1, 3, 4]`, amount 6)
- choices are made left to right and the future depends only on a little summary of the past

## Templates

```python
from functools import cache

# 1. Top-down: write the recursion, add memoization
@cache
def solve(i):
    if i == 0:
        return base
    return combine(solve(i - 1), solve(i - 2))

# 2. Bottom-up table
dp = [0] * (n + 1)
dp[0] = base
for i in range(1, n + 1):
    dp[i] = ...                       # from dp[i - 1], dp[i - 2], ...

# 3. Fibonacci-style, two variables (Climbing Stairs, Decode Ways)
prev, curr = 1, 1
for _ in range(n - 1):
    prev, curr = curr, prev + curr

# 4. Take or skip (House Robber)
previous, best = 0, 0
for x in nums:
    previous, best = best, max(best, previous + x)

# 5. Target-value table, minimising (Coin Change). Use any/sum instead of min for yes/no or counts
INF = amount + 1
dp = [0] + [INF] * amount
for a in range(1, amount + 1):
    for c in coins:
        if c <= a:
            dp[a] = min(dp[a], dp[a - c] + 1)

# 6. Prefix feasibility (Word Break)
ok = [True] + [False] * n
for end in range(1, n + 1):
    ok[end] = any(ok[end - len(w)] and s.startswith(w, end - len(w)) for w in words if len(w) <= end)

# 7. "Best ending at i" with look-back (Longest Increasing Subsequence)
dp = [1] * n
for i in range(n):
    for j in range(i):
        if nums[j] < nums[i]:
            dp[i] = max(dp[i], dp[j] + 1)
answer = max(dp)

# 8. Running max and min (Maximum Product Subarray)
largest = smallest = best = nums[0]
for x in nums[1:]:
    largest, smallest = max(x, largest * x, smallest * x), min(x, largest * x, smallest * x)
    best = max(best, largest)

# 9. Expand around a centre (palindromes)
def expand(left, right):
    while left >= 0 and right < n and s[left] == s[right]:
        left -= 1
        right += 1
    return left + 1, right            # the palindrome is s[left + 1 : right]
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 49 | Climbing Stairs | 70 | Easy | `ways(n) = ways(n-1) + ways(n-2)` |
| 50 | House Robber | 198 | Medium | take or skip, two running values |
| 51 | House Robber II | 213 | Medium | circle = max of two rows (drop first / drop last) |
| 52 | Longest Palindromic Substring | 5 | Medium | expand around every centre |
| 53 | Palindromic Substrings | 647 | Medium | each expansion step is one palindrome |
| 54 | Decode Ways | 91 | Medium | climbing stairs with validity checks on each step |
| 55 | Coin Change | 322 | Medium | `dp[a] = 1 + min(dp[a - coin])` |
| 56 | Maximum Product Subarray | 152 | Medium | track max **and** min ending here |
| 57 | Word Break | 139 | Medium | prefix is breakable if a word ends it and the rest is breakable |
| 58 | Longest Increasing Subsequence | 300 | Medium | best subsequence ending at `i`; or `tails` + binary search |

## Python tools worth knowing cold

- `functools.cache` (or `lru_cache(None)`) turns a recursive function into top-down DP in one
  line. Arguments must be hashable: pass indices, not lists.
- Deep recursion: Python stops at about 1000 nested calls by default. Top-down DP over 10,000
  states in a chain needs `sys.setrecursionlimit` or, better, the bottom-up form.
- Tuple assignment `a, b = b, a + b` updates two rolling values from their **old** values.
- `float("inf")` or a sentinel like `amount + 1` for "not reachable yet" in minimisation.
- `bisect.bisect_left(sorted_list, x)`: first index whose value is `>= x`.
- `s.startswith(word, start)` compares in place, without building a slice.
- `max(iterable, default=0)` avoids a crash on an empty iterable.
