# Explanation: 08. Longest Consecutive Sequence

## Intuition

With a set, "is `x + 1` there?" is an O(1) question, so a run can be followed number by number.
The only problem is doing that work more than once. Every run has exactly one smallest member, the
number `x` whose predecessor `x - 1` is missing. If you only ever start counting from those
"run starts", each run is walked exactly once.

## Approach

1. `values = set(nums)`.
2. For each `x` in `values`:
   - if `x - 1` is in `values`, skip `x`: it is not the start of its run;
   - otherwise count `length = 1`, and while `x + length` is in `values`, increase `length`;
   - update `best`.
3. Return `best` (0 for an empty input, since the loop never runs).

## Why this is O(n) despite the nested loop

The `while` loop looks like it could make the whole thing quadratic. It does not: the inner loop
only runs for run starts, and it then visits each member of that run once. Every number belongs to
exactly one run, so across the **entire** outer loop the inner loop does at most n steps in total.
Add the n start-checks and you get about 2n set lookups.

## Walkthrough

`nums = [100, 4, 200, 1, 3, 2]` → `values = {1, 2, 3, 4, 100, 200}`

| x | is x-1 present? | action | best |
|---|-----------------|--------|------|
| 100 | no (99) | start: 100, then 101 missing → length 1 | 1 |
| 4 | yes (3) | skip | 1 |
| 200 | no (199) | start: length 1 | 1 |
| 1 | no (0) | start: 1, 2, 3, 4, then 5 missing → length 4 | 4 |
| 3 | yes (2) | skip | 4 |
| 2 | yes (1) | skip | 4 |

## Complexity

- **Time:** O(n). Building the set is O(n); the loops do O(n) lookups in total (see above).
- **Space:** O(n) for the set.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| For each x, scan the list for x+1, x+2, ... | O(n³) worst | O(1) | Far too slow |
| Set, but start a walk from every number | O(n²) | O(n) | Times out on one long run |
| Sort, then count neighbours (skip duplicates) | O(n log n) | O(1)–O(n) | Passes the tests; not the O(n) asked for |
| Set + start only at run heads | O(n) | O(n) | The reference |
| Union-Find over the values | ~O(n) | O(n) | Works, much more code |

## Common mistakes

- Forgetting the `x - 1` check. The answers stay correct, but one long run costs O(n²).
- Looping over `nums` instead of the set. With many copies of a run's first number, each copy
  restarts the full walk. (This exact input is in the tests, and it also times out on LeetCode.)
- In the sorting approach: treating duplicates as a break in the run. `[1, 2, 2, 3]` is length 3.
- Returning 1 for an empty list.

## Pattern takeaway

**Use a set for O(1) neighbour checks, and make sure each chain is processed from exactly one
canonical starting point.** "Only start where there is no predecessor" is the trick that turns an
apparently quadratic scan into a linear one.
