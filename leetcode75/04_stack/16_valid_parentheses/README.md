# 16. Valid Parentheses

**LeetCode 20** · Easy · Stack

## Problem

You are given a string `s` made only of the six bracket characters `(`, `)`, `[`, `]`, `{`, `}`.
Return `True` if the brackets are balanced, otherwise `False`.

Balanced means all three of these hold:

- every opening bracket is closed by a bracket of the **same type**;
- brackets are closed in the right order: the most recently opened bracket that is still open
  must be closed first, so `([)]` is not balanced;
- every closing bracket has an opening bracket before it to match.

## Examples

```
Input:  s = "()[]{}"
Output: True
```

```
Input:  s = "{[]}"
Output: True          # properly nested
```

```
Input:  s = "([)]"
Output: False         # "[" was opened last, so "]" must come before ")"
```

```
Input:  s = "(("
Output: False         # never closed
```

## Constraints

- `1 <= len(s) <= 10_000`
- `s` contains only the characters `()[]{}`

## Your task

Fill in `Solution.isValid` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 16
```

Stuck? Go in this order: `./lc hint 16` → `explanation.md` → `reference.py`.
