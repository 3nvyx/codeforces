# Explanation: 71. Number of 1 Bits

## Intuition

The straightforward way is to look at each bit: `n & 1` reads the lowest one, `n >>= 1` moves on.
That takes one step per bit position.

A neater way takes one step per **1 bit**. Subtracting 1 from a number flips its lowest 1 bit
to 0 and turns all the 0s below it into 1s; everything above stays the same:

```
n       = 1011 0100
n - 1   = 1011 0011
n&(n-1) = 1011 0000     ← the lowest 1 is gone, nothing else changed
```

So `n & (n - 1)` deletes exactly one 1 bit. Count how many times you can do that before `n`
becomes 0.

## Approach

1. `count = 0`.
2. While `n != 0`: `n &= n - 1`, `count += 1`.
3. Return `count`.

## Walkthrough

`n = 11` (binary `1011`)

| n (binary) | n - 1 | n & (n - 1) | count |
|------------|-------|-------------|-------|
| 1011       | 1010  | 1010        | 1     |
| 1010       | 1001  | 1000        | 2     |
| 1000       | 0111  | 0000        | 3     |

`n` is now 0, so the answer is 3.

## Complexity

- **Time:** O(number of 1 bits), at most 32 steps. Effectively O(1).
- **Space:** O(1).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Check `n & 1`, then `n >>= 1`, until `n` is 0 | O(32) | O(1) | One step per bit position; just as acceptable |
| `bin(n).count("1")` | O(32) | O(32) | Fine in practice; an interviewer will then ask for the bit version |
| `n.bit_count()` | O(1) | O(1) | Built in since Python 3.10; know it exists, do not lead with it |
| `n & (n - 1)` loop (this one) | O(ones) | O(1) | |

## Common mistakes

- Looping a fixed 31 times, or shifting a mask only up to bit 30, and missing the top bit.
  `n = 2**31` and `n = 2**32 - 1` catch this.
- Writing `while n > 0` in a language with signed 32-bit integers, where a set top bit makes
  `n` negative. (Not an issue in Python, where the input here is never negative.)
- Operator precedence: `n & 1 == 1` is parsed as `n & (1 == 1)`. It happens to work for this
  exact test, but `n & 1 == 0` does not; write `(n & 1) == 0`.

## Pattern takeaway

**`n & (n - 1)` removes the lowest set bit.** It powers this count, the power-of-two test
(`n & (n - 1) == 0`), and one of the recurrences for Counting Bits.
