# 40. Combination Sum

**LeetCode 39** · Medium · Backtracking

## Problem

You are given a list `candidates` of **different** positive integers and a positive integer
`target`.

Return every **combination** of candidates whose sum is exactly `target`. A candidate may be
used as many times as you like within one combination.

Two combinations are the same if they use every number the same number of times; the order of
the numbers inside a combination does not matter. So `[2, 2, 3]`, `[2, 3, 2]` and `[3, 2, 2]`
are one combination and must be listed **once**.

Return the combinations as a list of lists. The combinations may come in any order, and the
numbers inside each one may be in any order. If no combination adds up to `target`, return
`[]`.

## Examples

```
Input:  candidates = [2, 3, 6, 7], target = 7
Output: [[2, 2, 3], [7]]
# 2 + 2 + 3 = 7 and 7 = 7. Nothing else works.
```

```
Input:  candidates = [2, 3, 5], target = 8
Output: [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
```

```
Input:  candidates = [2], target = 1
Output: []
```

## Constraints

- `1 <= len(candidates) <= 30`
- `2 <= candidates[i] <= 40`, all different, in no particular order
- `1 <= target <= 40`
- The inputs are chosen so that there are fewer than 150 combinations.
- One test has only 145 combinations but more than 9 million *orderings* of them. Generating
  every ordering and removing the repeats afterwards is too slow for it.

## Your task

Fill in `Solution.combinationSum` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 40
```

Stuck? Go in this order: `./lc hint 40` → `explanation.md` → `reference.py`.
