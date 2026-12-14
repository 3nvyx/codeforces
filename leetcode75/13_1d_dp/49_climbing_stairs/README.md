# 49. Climbing Stairs

**LeetCode 70** · Easy · 1-D Dynamic Programming

## Problem

A staircase has `n` steps. Each move takes you up either **1 step or 2 steps**. Count the number
of different sequences of moves that land exactly on step `n` (the top).

Two sequences are different if they differ at any move, so `1 + 2` and `2 + 1` count separately.

## Examples

```
Input:  n = 2
Output: 2             # 1+1, 2
```

```
Input:  n = 3
Output: 3             # 1+1+1, 1+2, 2+1
```

```
Input:  n = 4
Output: 5             # 1+1+1+1, 1+1+2, 1+2+1, 2+1+1, 2+2
```

## Constraints

- `1 <= n <= 45`

## Your task

Fill in `Solution.climbStairs` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 49
```

Stuck? Go in this order: `./lc hint 49` → `explanation.md` → `reference.py`.
