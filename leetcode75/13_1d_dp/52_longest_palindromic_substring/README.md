# 52. Longest Palindromic Substring

**LeetCode 5** · Medium · 1-D Dynamic Programming

## Problem

A **palindrome** is a string that reads the same forwards and backwards, like `"racecar"` or
`"abba"`. A single character is a palindrome. A **substring** is a contiguous block of
characters of `s` (no gaps, original order).

Given a string `s`, return the longest substring of `s` that is a palindrome.

If several palindromic substrings share the maximum length, return **any one** of them. The
tests accept every correct answer. Comparison is exact: `"A"` and `"a"` are different
characters.

## Examples

```
Input:  s = "babad"
Output: "bab"         # "aba" is equally long and also accepted
```

```
Input:  s = "cbbd"
Output: "bb"
```

```
Input:  s = "ac"
Output: "a"           # or "c": nothing longer than one character is a palindrome
```

```
Input:  s = "racecar"
Output: "racecar"     # the whole string
```

## Constraints

- `1 <= len(s) <= 1000`
- `s` contains only English letters (upper or lower case) and digits

The two largest tests allow 1 second instead of the usual 2. An O(n²) solution needs a small
fraction of that.

## Your task

Fill in `Solution.longestPalindrome` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 52
```

Stuck? Go in this order: `./lc hint 52` → `explanation.md` → `reference.py`.
