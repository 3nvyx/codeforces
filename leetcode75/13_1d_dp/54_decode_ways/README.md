# 54. Decode Ways

**LeetCode 91** · Medium · 1-D Dynamic Programming

## Problem

A message made of capital letters was encoded by replacing each letter with its position in the
alphabet, written without padding and without separators:

```
"A" -> "1",  "B" -> "2",  ...,  "Z" -> "26"
```

You are given the resulting string of digits `s`. Decoding means cutting `s` into pieces, where
every piece is one of the codes `"1"` to `"26"`. A piece may not have a leading zero: `"06"` is
not a code (only `"6"` is), and `"0"` on its own is not a code either.

Return the number of different ways to cut the whole string into valid pieces. If it cannot be
done at all, return `0`.

## Examples

```
Input:  s = "12"
Output: 2             # "1|2" = AB,  "12" = L
```

```
Input:  s = "226"
Output: 3             # "2|2|6" = BBF,  "22|6" = VF,  "2|26" = BZ
```

```
Input:  s = "06"
Output: 0             # a piece cannot start with 0
```

```
Input:  s = "10"
Output: 1             # only "10" = J; "1|0" fails because "0" is not a code
```

```
Input:  s = "27"
Output: 1             # "2|7" = BG; "27" is above 26
```

## Constraints

- `1 <= len(s) <= 100`
- `s` contains only the digits `0`–`9` and may start with `0`
- the answer always fits in a signed 32-bit integer (it is below 2³¹)

## Your task

Fill in `Solution.numDecodings` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 54
```

Stuck? Go in this order: `./lc hint 54` → `explanation.md` → `reference.py`.
