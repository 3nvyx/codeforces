# Explanation: 57. Word Break

## Intuition

Trying every way to cut the string is exponential: `"aaaa...a"` with the words `"a"` and `"aa"`
already has a Fibonacci number of splits. But most of that work is repeated. Whether the rest of
the string can be completed from position `i` has nothing to do with how the first `i`
characters were split. So there are only `n + 1` distinct questions:

> `breakable(i)`: can the prefix `s[:i]` be split into dictionary words?

A prefix `s[:end]` is breakable exactly when it has a **last word**: some dictionary word `w`
that matches the characters just before `end`, with the part before it, `s[:end - len(w)]`,
breakable too.

```
breakable(0)   = True
breakable(end) = any(breakable(end - len(w)) and s[end - len(w):end] == w  for w in wordDict)
```

## Approach

1. `breakable = [False] * (n + 1)`, `breakable[0] = True`.
2. For `end` in `1..n`, for each `word`: let `start = end - len(word)`. If `start >= 0`,
   `breakable[start]` is `True` and `s.startswith(word, start)`, set `breakable[end] = True` and
   stop checking words for this `end`.
3. Return `breakable[n]`.

`s.startswith(word, start)` compares in place without creating a slice.

## Walkthrough

`s = "cars"`, `wordDict = ["car", "ca", "rs"]`

| end | prefix | word that fits as the last piece | needs | breakable[end] |
|-----|--------|----------------------------------|-------|----------------|
| 0 | `""` | | | True |
| 1 | `"c"` | none | | False |
| 2 | `"ca"` | `"ca"` (start 0) | breakable[0] = True | True |
| 3 | `"car"` | `"car"` (start 0) | breakable[0] = True | True |
| 4 | `"cars"` | `"rs"` (start 2) | breakable[2] = True | True |

Answer: `True`. Both `"ca"` and `"car"` are recorded as reachable cut points, so the choice
between them is never made too early.

## Complexity

Let `n = len(s)`, `m = len(wordDict)`, `L` = the longest word (at most 20).

- **Time:** O(n · m · L). For each of the `n` end positions, each word is compared once.
  At most 300 × 1000 × 20 character comparisons.
- **Space:** O(n) for the table.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Backtracking over all splits | exponential | O(n) | Never finishes on `"aaa…ab"` with words `a`, `aa`, … |
| Backtracking + memo on the start index | O(n · m · L) | O(n) | Top-down version; recursion depth up to `n` |
| Table over end positions, loop over words (this one) | O(n · m · L) | O(n) | |
| Table, loop over start positions with a `set` of words | O(n · L · L) | O(n + total letters) | Check `s[start:end] in words` for the up to `L` possible lengths; better when the dictionary is large |
| Greedy longest / shortest match | O(n · m) | O(1) | Wrong |

## Common mistakes

- Greedy matching (see `"cars"`; for shortest-first try `"abcd"` with `["ab", "abc", "d"]`).
- Backtracking without memoization. It passes the small examples and hangs on repetitive input.
- Returning `True` as soon as some word matches a prefix, without checking that the remainder
  can be completed.
- Forgetting `breakable[0] = True`, so no first word can ever be placed.
- Checking `s[start:end] in wordDict` against the **list**: that is a linear scan per check.
  Convert the dictionary to a `set` first if you use this form.
- Assuming each word may be used only once.

## Pattern takeaway

**Prefix-feasibility DP:** `dp[i]` = "the first `i` items can be handled", and `dp[i]` is true
when some valid last piece ends at `i` and `dp` is true where that piece starts. Change `any`
to `sum` and it counts the splits (Decode Ways, problem 54); change it to `min(... + 1)` and it
is Coin Change (problem 55).
