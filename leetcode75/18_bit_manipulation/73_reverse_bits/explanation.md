# Explanation: 73. Reverse Bits

## Intuition

Reverse a row of 32 bits the way you would reverse a stack of cards: take them off one pile
from the bottom and put each one on the bottom of a new pile, pushing the earlier ones up.

- Take from `n`: `n & 1` is its lowest bit; `n >>= 1` discards it.
- Put on `result`: `result << 1` moves everything up one place; `| bit` fills the new lowest
  place.

The first bit taken from `n` (its lowest) gets pushed up by the 31 later rounds, so it finishes
as the top bit. The last bit taken (the top bit of `n`) is never pushed, so it finishes lowest.
That is the reversal.

It has to be exactly 32 rounds. The width is part of the problem: the leading zeros of `n`
become trailing zeros of the answer, and they only appear if you keep shifting after `n` has
run out of 1 bits.

## Approach

1. `result = 0`.
2. Repeat 32 times: `result = (result << 1) | (n & 1)`; `n >>= 1`.
3. Return `result`.

## Walkthrough

The same procedure on an 8-bit number, to keep the table short: `n = 00001101` (13).

| round | n before  | n & 1 | result after |
|-------|-----------|-------|--------------|
| 1     | 00001101  | 1     | 00000001     |
| 2     | 00000110  | 0     | 00000010     |
| 3     | 00000011  | 1     | 00000101     |
| 4     | 00000001  | 1     | 00001011     |
| 5     | 00000000  | 0     | 00010110     |
| 6     | 00000000  | 0     | 00101100     |
| 7     | 00000000  | 0     | 01011000     |
| 8     | 00000000  | 0     | 10110000     |

`00001101` reversed is `10110000`. Rounds 5 to 8 read only zeros, but they are what move
`1011` into the high half. Stopping after round 4 would return `1011` = 11.

## Complexity

- **Time:** O(1). Always 32 rounds.
- **Space:** O(1).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| `int(format(n, "032b")[::-1], 2)` | O(32) | O(32) | Correct if you pad to 32 digits; a string trick, not a bit one |
| For each `i`, if bit `i` of `n` is set, set bit `31 - i` of the result | O(32) | O(1) | Same idea, addressed by position |
| Swap halves, then quarters, bytes, nibbles, pairs, single bits using masks | O(log 32) | O(1) | The follow-up when the function is called many times |
| Shift-and-append loop (this one) | O(32) | O(1) | |

## Common mistakes

- Looping `while n:` instead of 32 times. `n = 1` then returns 1 instead of 2147483648.
- Using `bin(n)[2:][::-1]` without padding: the leading zeros are lost, so the reversed number
  is too small. Pad with `format(n, "032b")` or `.zfill(32)`.
- Shifting `result` *after* inserting the bit on every round, which leaves one extra shift at
  the end (the answer comes out doubled and overflows 32 bits). Shift first, then insert.
- Expecting overflow to cut the value to 32 bits. Python integers never overflow; here that is
  harmless because exactly 32 bits are ever shifted in.

## Pattern takeaway

**Peel bits off one number with `& 1` and `>>`, push them onto another with `<<` and `|`.**
And in Python, "32-bit" is never automatic: the loop count (or a mask) is where the width
comes from.
