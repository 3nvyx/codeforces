# Explanation: 40. Combination Sum

## Intuition

Think of the search as a tree of decisions. At the root nothing is chosen and the whole target
remains. Each branch picks one candidate and subtracts it. A branch that reaches exactly 0 is
a solution; a branch that would go below 0 is dead.

If every level may pick any candidate, the tree contains each combination once per ordering:
`[2, 2, 3]`, `[2, 3, 2]`, `[3, 2, 2]`. To get each combination once, fix one canonical order
and only generate that: **the picks must follow the order of the candidate list**. After
choosing the candidate at index `i`, later picks come from index `i` onward. Each combination
then appears exactly once, namely in "candidate-list order", and none is missed, because every
combination can be written in that order.

Backtracking means walking this tree depth-first with one shared `path` list: add a number,
explore everything below, take the number off again, try the next one.

## Approach

1. Sort `candidates` (optional, but it enables the early `break`).
2. `backtrack(start, remaining)`:
   - if `remaining == 0`: append a copy of `path` to the result and return;
   - for `i` from `start` to the end:
     - if `candidates[i] > remaining`: `break` (all later ones are larger too);
     - append `candidates[i]` to `path`;
     - `backtrack(i, remaining - candidates[i])` (same `i`: reuse is allowed);
     - pop it from `path`.
3. Call `backtrack(0, target)`.

## Walkthrough

`candidates = [2, 3, 6, 7]`, `target = 7`. Each line is a node of the decision tree:
`path` (remaining).

```
[] (7)
├─ [2] (5)
│  ├─ [2, 2] (3)
│  │  ├─ [2, 2, 2] (1)      2 > 1: stop, nothing fits
│  │  └─ [2, 2, 3] (0)      ✔ save [2, 2, 3]
│  └─ [2, 3] (2)            3 > 2: stop (2 is not tried: it is before the start index)
├─ [3] (4)
│  └─ [3, 3] (1)            3 > 1: stop
├─ [6] (1)                  6 > 1: stop
└─ [7] (0)                  ✔ save [7]
```

Note the node `[2, 3] (2)`: adding a 2 would reach the target, but that is the combination
`[2, 2, 3]` again, already found in its canonical order. The start index is what skips it.

## Complexity

Let `T` be the target and `M` the smallest candidate. A combination has at most `T / M`
numbers, which is the maximum depth of the tree.

- **Time:** exponential in the worst case, roughly O(N^(T/M)) for `N` candidates, since each
  level branches up to `N` ways. The early `break` and the small limits (target ≤ 40) keep the
  real tree tiny.
- **Space:** O(T / M) for the recursion and `path`, not counting the output.

## Other approaches

| Approach | Note |
|----------|------|
| Backtracking with a start index (this one) | Generates each combination exactly once |
| "Take it or skip it": at index `i`, either use `candidates[i]` (stay at `i`) or move on to `i + 1` for good | The same tree drawn as a binary tree; equally good |
| Table over sums: for each candidate in turn, extend the combinations for `t - candidate` to get those for `t` | Bottom-up version; handy when only the *number* of combinations is wanted |
| Try every ordering, sort each result, remove duplicates with a set | Correct but explores millions of orderings: too slow |

## Common mistakes

- Appending `path` itself instead of a copy (`path[:]`). All saved entries then point to the
  same list, which is empty when the search ends.
- Recursing with `i + 1`: that forbids using a number twice (it solves a different problem).
- Recursing from index 0 every time: that produces every ordering.
- Using `break` on a too-large candidate without sorting first. With unsorted candidates a
  smaller one may come later; use `continue`, or sort.
- Forgetting to pop after the recursive call, so `path` keeps growing.

## Pattern takeaway

**Backtracking = choose, explore, un-choose, and a start index turns "orderings" into
"combinations".** The three knobs of this template (reuse allowed? → `i` or `i + 1`; order
matters? → start index or not; duplicates in the input? → skip equal neighbours) cover subsets,
permutations and all the Combination Sum variants.
