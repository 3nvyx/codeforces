# Explanation: 72. Counting Bits

## Intuition

Every number `i` is a smaller number with one more binary digit written at the end:

```
i      = (i >> 1) followed by the bit (i & 1)
6 = 110 = 11 followed by 0        →  bits(6) = bits(3) + 0
7 = 111 = 11 followed by 1        →  bits(7) = bits(3) + 1
```

So `bits(i) = bits(i >> 1) + (i & 1)`. Since `i >> 1` is smaller than `i`, filling the list from
left to right means the value you need is always already there. That is a DP where each entry
costs O(1).

## Approach

1. `ans = [0] * (n + 1)` (this already makes `ans[0] = 0`).
2. For `i = 1 .. n`: `ans[i] = ans[i >> 1] + (i & 1)`.
3. Return `ans`.

## Walkthrough

`n = 5`

| i | binary | i >> 1 | ans[i >> 1] | i & 1 | ans[i] |
|---|--------|--------|-------------|-------|--------|
| 0 | 0      | -      | -           | -     | 0      |
| 1 | 1      | 0      | 0           | 1     | 1      |
| 2 | 10     | 1      | 1           | 0     | 1      |
| 3 | 11     | 1      | 1           | 1     | 2      |
| 4 | 100    | 2      | 1           | 0     | 1      |
| 5 | 101    | 2      | 1           | 1     | 2      |

Result: `[0, 1, 1, 2, 1, 2]`.

## Complexity

- **Time:** O(n). One constant-time step per entry.
- **Space:** O(1) besides the output list.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Count the bits of every number separately (`bin(i).count("1")` or a loop) | O(n log n) | O(1) | Fast enough to pass here, but it is the answer the problem wants you to improve on |
| `ans[i] = ans[i & (i - 1)] + 1` | O(n) | O(1) | Drop the lowest 1 bit instead of the last digit |
| `ans[i] = 1 + ans[i - offset]`, where `offset` is the largest power of two `<= i` | O(n) | O(1) | The version usually shown first; needs bookkeeping for `offset` |
| `ans[i] = ans[i >> 1] + (i & 1)` (this one) | O(n) | O(1) | Shortest |

## Common mistakes

- Returning a list of length `n` instead of `n + 1`: the range is `0..n` inclusive.
- Crashing or returning `[]` for `n = 0`; the answer is `[0]`.
- Writing `ans[i >> 1] + i & 1`. `+` binds tighter than `&`, so this computes
  `(ans[i >> 1] + i) & 1`. Keep the parentheses around `i & 1`.
- In the power-of-two version, updating `offset` at the wrong moment (it doubles exactly when
  `i == offset * 2`).

## Pattern takeaway

**Bit problems over a whole range `0..n` are usually DP: express `f(i)` through a smaller number
that differs by one bit** (`i >> 1`, or `i & (i - 1)`). Looking for "the same number with one
bit removed" is the standard way to find the recurrence.
