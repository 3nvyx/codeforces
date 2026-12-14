# 71. Number of 1 Bits

**LeetCode 191** · Easy · Bit Manipulation

## Problem

You are given a non-negative integer `n` that fits in 32 bits. Write it in binary and return
how many of its digits are `1`. (This count is also called the Hamming weight of `n`.)

For example, 11 is `1011` in binary, which has three 1s, so the answer is 3. Zero has no 1 bits,
so the answer for `n = 0` is 0.

## Examples

```
Input:  n = 11
Output: 3             # 1011
```

```
Input:  n = 128
Output: 1             # 10000000
```

```
Input:  n = 2147483645
Output: 30            # 1111111111111111111111111111101
```

```
Input:  n = 4294967295
Output: 32            # all 32 bits are 1
```

## Constraints

- `0 <= n <= 2**32 - 1` (any unsigned 32-bit value; LeetCode's current version only uses
  `1 <= n <= 2**31 - 1`, a correct solution handles both)

## Your task

Fill in `Solution.hammingWeight` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 71
```

Stuck? Go in this order: `./lc hint 71` → `explanation.md` → `reference.py`.
