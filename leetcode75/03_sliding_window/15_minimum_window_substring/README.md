# 15. Minimum Window Substring

**LeetCode 76** · Hard · Sliding Window

## Problem

You are given two strings `s` and `t`. Find the shortest substring (contiguous run) of `s` that
contains every character of `t`, **counting duplicates**: if `t` has two `'a'`s, the substring
needs at least two `'a'`s. Extra characters in the substring are fine, and the characters may
appear in any order.

Return that substring. If no substring of `s` covers `t`, return the empty string `""`.

Characters are case-sensitive (`'a'` and `'A'` are different). If several windows share the
shortest length, any one of them is accepted (LeetCode's own tests always have a unique answer).

## Examples

```
Input:  s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"        # the shortest piece of s holding an A, a B and a C
```

```
Input:  s = "a", t = "a"
Output: "a"
```

```
Input:  s = "a", t = "aa"
Output: ""            # t needs two a's, s has only one
```

```
Input:  s = "aaflslflsldkalskaaa", t = "aaa"
Output: "aaa"         # the three a's at the end; earlier windows with three a's are longer
```

## Constraints

- `1 <= len(s), len(t) <= 100_000`
- `s` and `t` contain only uppercase and lowercase English letters

## Your task

Fill in `Solution.minWindow` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 15
```

Stuck? Go in this order: `./lc hint 15` → `explanation.md` → `reference.py`.
