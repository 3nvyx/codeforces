# 75. Sum of Two Integers

**LeetCode 371** · Medium · Bit Manipulation

## Problem

You are given two integers `a` and `b`. Return their sum, but compute it **without using the
`+` or `-` operators**. Either number may be negative, zero or positive.

The intended tools are the bit operators: `&`, `|`, `^`, `~`, `<<`, `>>`.

The rule is enforced. Besides checking your answers, one test reads the source code of
`getSum` (and of any helper in the file that it calls) and fails if it finds:

- the binary `+` or `-` operator, or `+=` / `-=`;
- a call to `sum()`;
- `operator.add`, `operator.sub` or the `__add__` / `__sub__` methods.

Writing a negative literal such as `-1` is fine. So is arithmetic between number literals only
(`2**31 - 1`), although a hex literal (`0x7FFFFFFF`) is cleaner.

One Python-specific point you will need: Python integers have no fixed width, while this
problem is designed around 32-bit integers. The inputs are small, so every sum fits easily in a
signed 32-bit value; how to make Python behave as if it had 32 bits is part of the exercise.

## Examples

```
Input:  a = 1, b = 2
Output: 3
```

```
Input:  a = 2, b = 3
Output: 5
```

```
Input:  a = -2, b = 3
Output: 1
```

```
Input:  a = -5, b = -7
Output: -12
```

## Constraints

- `-1000 <= a, b <= 1000`

## Your task

Fill in `Solution.getSum` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 75
```

Stuck? Go in this order: `./lc hint 75` → `explanation.md` → `reference.py`.
