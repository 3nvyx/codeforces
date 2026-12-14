# 72. Counting Bits

**LeetCode 338** · Easy · Bit Manipulation

## Problem

You are given a non-negative integer `n`. Return a list `ans` of length `n + 1` where `ans[i]`
is the number of `1` digits in the binary form of `i`, for every `i` from `0` to `n` inclusive.

So the list always starts with `ans[0] = 0` (zero has no 1 bits), and for `n = 0` the answer is
just `[0]`.

The interesting version runs in O(n) total: compute each entry in constant time from entries
you already have, instead of counting the bits of every number from scratch.

## Examples

```
Input:  n = 2
Output: [0, 1, 1]               # 0 -> 0, 1 -> 1, 2 -> 10
```

```
Input:  n = 5
Output: [0, 1, 1, 2, 1, 2]      # 3 -> 11, 4 -> 100, 5 -> 101
```

```
Input:  n = 0
Output: [0]
```

## Constraints

- `0 <= n <= 100_000`

## Your task

Fill in `Solution.countBits` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 72
```

Stuck? Go in this order: `./lc hint 72` → `explanation.md` → `reference.py`.
