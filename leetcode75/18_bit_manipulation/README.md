# 18 · Bit Manipulation

## The pattern

Treat an integer as a row of bits and work on the bits directly. The whole group rests on a
small set of identities; once you know them, each problem is two or three lines.

| Operator | Meaning | Per-bit rule |
|----------|---------|--------------|
| `a & b`  | AND     | 1 only if both bits are 1 |
| `a \| b` | OR      | 1 if at least one bit is 1 |
| `a ^ b`  | XOR     | 1 if the bits differ |
| `~a`     | NOT     | flips every bit (in Python `~a == -a - 1`) |
| `a << k` | shift left  | appends `k` zero bits (multiplies by 2ᵏ) |
| `a >> k` | shift right | drops the lowest `k` bits (floor-divides by 2ᵏ) |

**Python has no fixed width.** Its integers grow as needed and negative numbers behave as if
they had infinitely many leading 1 bits. Whenever a problem says "32-bit", you supply the width
yourself: loop exactly 32 times, or cut results down with `& 0xFFFFFFFF`.

## Reach for it when

- the statement talks about binary representation, bits, powers of two, or "32-bit integer"
- every value appears twice except one, or one value is missing from a known range (XOR)
- you must do arithmetic without the arithmetic operators
- a set of at most ~20 small items would fit in one integer used as a bitmask

## Templates

```python
# 1. Looking at and changing single bits
x & 1                  # lowest bit (1 if x is odd)
(x >> i) & 1           # bit i
x | (1 << i)           # set bit i
x & ~(1 << i)          # clear bit i
x ^ (1 << i)           # flip bit i

# 2. The lowest set bit
x & (x - 1)            # x with its lowest 1 bit cleared
x & -x                 # only the lowest 1 bit
x & (x - 1) == 0       # x is a power of two (for x > 0)

# 3. Walk the bits from the low end
while x:
    bit = x & 1
    x >>= 1

# 4. XOR cancels pairs: a ^ a == 0, a ^ 0 == a, and order does not matter
acc = 0
for v in values:
    acc ^= v           # whatever appeared an odd number of times is left

# 5. Forcing 32 bits
MASK = 0xFFFFFFFF
x &= MASK                              # keep the low 32 bits
if x > 0x7FFFFFFF:                     # top bit set: this pattern means a negative number
    x = ~(x ^ MASK)                    # reinterpret as a signed 32-bit value
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 71 | Number of 1 Bits | 191 | Easy | `n & (n - 1)` removes the lowest 1 bit |
| 72 | Counting Bits | 338 | Easy | `bits[i] = bits[i >> 1] + (i & 1)` |
| 73 | Reverse Bits | 190 | Easy | 32 times: shift the result left, move one bit across |
| 74 | Missing Number | 268 | Easy | XOR all indices with all values |
| 75 | Sum of Two Integers | 371 | Medium | XOR adds without carry, AND finds the carries |

## Python tools worth knowing cold

- `bin(x)` → `'0b1011'`; `format(x, "032b")` → 32 characters with leading zeros; `int("1011", 2)` → 11
- `x.bit_count()` (number of 1 bits, Python 3.10+) and `x.bit_length()`
- hex literals: `0xFF` = eight 1 bits, `0xFFFFFFFF` = thirty-two, `0x7FFFFFFF` = largest signed 32-bit value
- `functools.reduce(operator.xor, values)` XORs a whole list
- operator precedence: `&`, `^`, `|` bind *looser* than `==` and `+`, so write `(x & 1) == 0`
