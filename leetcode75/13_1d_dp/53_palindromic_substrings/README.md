# 53. Palindromic Substrings

**LeetCode 647** · Medium · 1-D Dynamic Programming

## Problem

A **palindrome** reads the same forwards and backwards. A **substring** is a contiguous block of
characters of `s`. A single character is a palindrome.

Given a string `s`, return how many of its substrings are palindromes.

Substrings are counted by **position**: two substrings that start or end at different indices
count separately even when they contain the same letters.

## Examples

```
Input:  s = "abc"
Output: 3             # "a", "b", "c"
```

```
Input:  s = "aaa"
Output: 6             # "a" three times, "aa" twice, "aaa" once
```

```
Input:  s = "abba"
Output: 6             # "a", "b", "b", "a", "bb", "abba"
```

## Constraints

- `1 <= len(s) <= 1000`
- `s` consists of lowercase English letters

## Your task

Fill in `Solution.countSubstrings` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 53
```

Stuck? Go in this order: `./lc hint 53` → `explanation.md` → `reference.py`.
