# 14. Longest Repeating Character Replacement

**LeetCode 424** · Medium · Sliding Window

## Problem

You are given a string `s` of uppercase English letters and an integer `k`. You may perform at
most `k` replacements; each one picks any position in `s` and changes its letter to any other
uppercase letter.

After doing so, look for the longest substring (contiguous run) made of a single repeated
letter. Return the greatest length you can achieve.

You do not have to use all `k` replacements, and the answer can never be longer than `s`.

## Examples

```
Input:  s = "ABAB", k = 2
Output: 4             # turn both A's into B's (or both B's into A's): "BBBB"
```

```
Input:  s = "AABABBA", k = 1
Output: 4             # change the A at index 3: "AABBBBA" contains "BBBB"
```

```
Input:  s = "ABCDE", k = 0
Output: 1             # no replacements allowed, no letter repeats
```

## Constraints

- `1 <= len(s) <= 100_000`
- `s` contains only uppercase English letters `A`-`Z`
- `0 <= k <= len(s)`

## Your task

Fill in `Solution.characterReplacement` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 14
```

Stuck? Go in this order: `./lc hint 14` → `explanation.md` → `reference.py`.
