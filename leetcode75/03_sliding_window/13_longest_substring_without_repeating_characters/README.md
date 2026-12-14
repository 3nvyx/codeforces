# 13. Longest Substring Without Repeating Characters

**LeetCode 3** · Medium · Sliding Window

## Problem

You are given a string `s`. Return the length of the longest substring in which no character
appears more than once.

A *substring* is a contiguous run of characters of `s` (no gaps, original order). Characters are
compared exactly: `'a'` and `'A'` are different, and a space is a character like any other. For
the empty string the answer is `0`.

## Examples

```
Input:  s = "abcabcbb"
Output: 3             # "abc"
```

```
Input:  s = "bbbbb"
Output: 1             # "b"
```

```
Input:  s = "pwwkew"
Output: 3             # "wke". Note "pwke" is not a substring: its letters are not adjacent in s.
```

```
Input:  s = ""
Output: 0
```

## Constraints

- `0 <= len(s) <= 50_000`
- `s` may contain letters, digits, symbols and spaces (printable ASCII)

## Your task

Fill in `Solution.lengthOfLongestSubstring` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 13
```

Stuck? Go in this order: `./lc hint 13` → `explanation.md` → `reference.py`.
