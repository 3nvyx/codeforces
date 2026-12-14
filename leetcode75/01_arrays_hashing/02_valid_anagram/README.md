# 02. Valid Anagram

**LeetCode 242** · Easy · Arrays & Hashing

## Problem

You are given two strings, `s` and `t`. Return `True` if `t` is an anagram of `s`, otherwise
`False`.

Two strings are anagrams when they are built from exactly the same letters, each used the same
number of times; only the order may differ. `"listen"` and `"silent"` are anagrams. `"aab"` and
`"abb"` are not: same letters, different counts.

## Examples

```
Input:  s = "anagram", t = "nagaram"
Output: True
```

```
Input:  s = "rat", t = "car"
Output: False         # t has a 'c', s does not
```

```
Input:  s = "ab", t = "a"
Output: False         # different lengths can never be anagrams
```

## Constraints

- `1 <= len(s), len(t) <= 50_000`
- both strings contain only lowercase English letters

## Your task

Fill in `Solution.isAnagram` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 2
```

Stuck? Go in this order: `./lc hint 2` → `explanation.md` → `reference.py`.
