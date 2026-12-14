# 60. Longest Common Subsequence

**LeetCode 1143** · Medium · 2-D Dynamic Programming

## Problem

A **subsequence** of a string is what remains after deleting any number of characters (possibly
none) without changing the order of the rest. For example `"ace"` is a subsequence of `"abcde"`
(delete `b` and `d`), while `"aec"` is not (the order is wrong). The kept characters do not need
to be next to each other.

A **common subsequence** of two strings is a string that is a subsequence of both.

Given two strings `text1` and `text2`, return the **length** of their longest common
subsequence. If they have no character in common, return `0`.

## Examples

```
Input:  text1 = "abcde", text2 = "ace"
Output: 3             # "ace"
```

```
Input:  text1 = "abc", text2 = "abc"
Output: 3             # the strings themselves
```

```
Input:  text1 = "abc", text2 = "def"
Output: 0
```

```
Input:  text1 = "ab", text2 = "ba"
Output: 1             # "a" or "b". Not 2: the order must be the same in both strings
```

## Constraints

- `1 <= len(text1), len(text2) <= 1000`
- both strings consist of lowercase English letters

## Your task

Fill in `Solution.longestCommonSubsequence` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 60
```

Stuck? Go in this order: `./lc hint 60` → `explanation.md` → `reference.py`.
