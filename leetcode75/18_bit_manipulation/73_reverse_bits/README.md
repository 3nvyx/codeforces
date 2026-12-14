# 73. Reverse Bits

**LeetCode 190** · Easy · Bit Manipulation

## Problem

You are given an unsigned 32-bit integer `n`. Write it as exactly 32 binary digits (padding
with leading zeros), reverse the order of those 32 digits, and return the number the reversed
digits represent.

The width is always 32, however small `n` is. So `n = 1` (thirty-one 0s followed by a 1)
becomes a 1 followed by thirty-one 0s, which is 2147483648, not 1.

The result is also an unsigned 32-bit value, so it is between `0` and `2**32 - 1`.

## Examples

```
Input:  n = 43261596
        00000010100101000001111010011100
Output: 964176192
        00111001011110000010100101000000
```

```
Input:  n = 1
        00000000000000000000000000000001
Output: 2147483648
        10000000000000000000000000000000
```

```
Input:  n = 4294967293
        11111111111111111111111111111101
Output: 3221225471
        10111111111111111111111111111111
```

```
Input:  n = 0
Output: 0
```

## Constraints

- `0 <= n <= 2**32 - 1` (any unsigned 32-bit value)

## Your task

Fill in `Solution.reverseBits` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 73
```

Stuck? Go in this order: `./lc hint 73` → `explanation.md` → `reference.py`.
