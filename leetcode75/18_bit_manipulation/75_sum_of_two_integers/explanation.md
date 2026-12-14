# Explanation: 75. Sum of Two Integers

## Intuition

Add two bits and there are only four cases:

| bit of a | bit of b | digit written | carry out |
|----------|----------|---------------|-----------|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |

The "digit written" column is XOR. The "carry out" column is AND. Applied to whole numbers:

- `a ^ b` adds every column at once but forgets all the carries;
- `(a & b) << 1` is exactly those forgotten carries, moved one place left to the column that
  should receive them.

So `a + b = (a ^ b) + ((a & b) << 1)`. That still contains a `+`, but it is the same problem
with two new numbers, so apply the same step again, and again. Each round pushes the carries at
least one place further left, so they eventually run out. When the carry is 0, the XOR part is
the finished sum.

Negative numbers need no special treatment in principle: in two's complement (how computers
store signed integers) the same bit-level addition works for every sign combination, as long as
it happens in a fixed number of bits and anything carried past the top bit is thrown away.

## The Python problem, and the 32-bit mask

Python integers are not fixed-width. A negative number behaves as if it had endless 1 bits on
the left (`-1` is `...11111111`), so a carry never "falls off the end". Try `a = -1, b = 1`
without any precautions:

```
a = -1, b = 1   →   a = -2, b = 2   →   a = -4, b = 4   →   a = -8, b = 8   →   ... forever
```

The fix is to simulate a 32-bit machine by hand:

1. **Cut every intermediate result to 32 bits** with `& 0xFFFFFFFF` (thirty-two 1 bits). A carry
   that moves past bit 31 is masked away, just as it would be discarded by real hardware, so
   the loop always ends within 32 rounds.
2. **Translate the final 32-bit pattern back into a Python integer.** After masking, `a` is a
   number between 0 and `0xFFFFFFFF`. Patterns up to `0x7FFFFFFF` (top bit 0) are ordinary
   non-negative numbers. Patterns above that have the top bit set, which in 32-bit two's
   complement means a negative number: `0xFFFFFFFF` is -1, `0xFFFFFFFE` is -2, and so on.

The conversion for step 2 is `~(a ^ 0xFFFFFFFF)`:

- `a ^ 0xFFFFFFFF` flips the low 32 bits (the higher bits stay 0);
- `~` then flips *every* bit, the low 32 back to what they were and all the higher bits to 1.

The net effect is "keep the low 32 bits, fill everything above with 1s", which is how Python
represents that negative number. Example: `a = 0xFFFFFFFF` → `a ^ MASK = 0` → `~0 = -1`.

## Approach

1. `MASK = 0xFFFFFFFF`, `MAX_INT = 0x7FFFFFFF`.
2. While `b != 0`:
   - `carry = (a & b) << 1`
   - `a = (a ^ b) & MASK`
   - `b = carry & MASK`
3. If `a <= MAX_INT` return `a`; otherwise return `~(a ^ MASK)`.

## Walkthrough

`a = 5, b = 3` (showing 4 bits)

| round | a    | b    | a ^ b | (a & b) << 1 |
|-------|------|------|-------|--------------|
| 1     | 0101 | 0011 | 0110  | 0010         |
| 2     | 0110 | 0010 | 0100  | 0100         |
| 3     | 0100 | 0100 | 0000  | 1000         |
| 4     | 0000 | 1000 | 1000  | 0000         |

`b` is now 0 and `a = 1000` = 8.

`a = 2, b = -3`: `2 & -3` is 0, so there is no carry at all. `2 ^ -3` is `-1`, and
`-1 & MASK = 0xFFFFFFFF`. The loop ends with `a = 0xFFFFFFFF`, which is above `MAX_INT`, so the
result is `~(0xFFFFFFFF ^ MASK) = ~0 = -1`. Correct: 2 + (-3) = -1.

`a = -1, b = 1` with the mask: the carry climbs one bit per round (2, 4, 8, ...) while `a`
loses its low 1 bits; after 32 rounds the carry is `2**32`, the mask turns it into 0, and `a`
is 0.

## Complexity

- **Time:** O(1). At most 32 rounds, since each round moves the carries at least one bit left
  inside a 32-bit window.
- **Space:** O(1).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| `return a + b`, `sum([a, b])`, `operator.add(a, b)` | O(1) | O(1) | Breaks the rule; the source check rejects all three |
| Recursive form: `getSum(a ^ b, (a & b) << 1)` with the same masking | O(1) | O(32) stack | Same algorithm |
| Bit-by-bit full adder: for each of the 32 positions compute digit and carry | O(32) | O(1) | Longer, sometimes easier to explain on a whiteboard |
| XOR / AND-carry loop with a 32-bit mask (this one) | O(1) | O(1) | |

In Java or C++ the loop is the entire solution, because `int` is already 32 bits wide. The mask
and the final conversion are the price of Python's unlimited integers.

## Common mistakes

- No mask. Positive inputs work, and then the first mixed-sign case such as `-1 + 1` never
  terminates.
- Masking but forgetting the final conversion, so `2 + (-3)` returns 4294967295 instead of -1.
- Computing the new `a` before the carry (`a = a ^ b` first, then `(a & b) << 1` using the
  *new* `a`). Compute the carry first, or update both in one tuple assignment.
- Using `a < MAX_INT` instead of `a <= MAX_INT` (off by one at the boundary), or testing the
  sign of the *inputs* rather than the top bit of the result.
- Sneaking the operator back in with `a - (-b)`, `+=` or `sum()`. For the constants, prefer hex
  literals (`0xFFFFFFFF`) over `2**32 - 1`.

## Pattern takeaway

**XOR is addition without carry; AND (shifted left) is the carry.** And whenever a Python
solution depends on fixed-width behaviour, add the width yourself: mask with `0xFFFFFFFF` after
each step, and convert patterns above `0x7FFFFFFF` back to negatives at the end.
