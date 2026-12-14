# 09. Valid Palindrome

**LeetCode 125** · Easy · Two Pointers

## Problem

You are given a string `s`. Decide whether it is a palindrome under these rules:

- only letters (`a`-`z`, `A`-`Z`) and digits (`0`-`9`) count; spaces, punctuation, underscores
  and every other symbol are ignored
- uppercase and lowercase are the same letter

A palindrome reads the same from left to right and from right to left. Return `True` if the
characters that count form a palindrome, otherwise `False`. If nothing is left after ignoring
the symbols, the (empty) text counts as a palindrome, so return `True`.

## Examples

```
Input:  s = "A man, a plan, a canal: Panama"
Output: True          # counts as "amanaplanacanalpanama"
```

```
Input:  s = "race a car"
Output: False         # counts as "raceacar"
```

```
Input:  s = " "
Output: True          # nothing left to compare
```

```
Input:  s = "0P"
Output: False         # digits count: "0p" is not a palindrome
```

## Constraints

- `1 <= len(s) <= 200_000`
- `s` contains only printable ASCII characters

## Your task

Fill in `Solution.isPalindrome` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 9
```

Stuck? Go in this order: `./lc hint 9` → `explanation.md` → `reference.py`.
