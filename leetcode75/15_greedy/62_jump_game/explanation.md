# Explanation: 62. Jump Game

## Intuition

The key fact: **the set of reachable indices is always a solid block `0..farthest`**. If some
jump from `i` lands on `k`, the same jump made shorter lands on every index between `i` and `k`,
so there are never holes. That means one number, the farthest reachable index, tells you
everything about the past.

Sweep left to right. Standing on a reachable index `i`, you can get as far as `i + nums[i]`, so
`farthest` becomes the larger of the two. If you ever arrive at an index beyond `farthest`,
there is a gap no jump can cross and the answer is `False`. Nothing to undo, nothing to
remember besides that one number: a greedy.

## Approach

1. `farthest = 0`.
2. For `i` from `0` to the end:
   - if `i > farthest`, return `False` (index `i` cannot be reached, so neither can the end);
   - `farthest = max(farthest, i + nums[i])`.
3. Return `True`: the loop stood on every index, including the last.

## Walkthrough

`nums = [3, 2, 1, 0, 4]`

| i | nums[i] | i > farthest? | farthest after |
|---|---------|---------------|----------------|
| 0 | 3       | no (0 > 0)    | 3              |
| 1 | 2       | no            | max(3, 3) = 3  |
| 2 | 1       | no            | max(3, 3) = 3  |
| 3 | 0       | no            | max(3, 3) = 3  |
| 4 | 4       | **yes** (4 > 3) | return `False` |

Every index from 0 to 2 points at index 3 at best, and index 3 goes nowhere.

`nums = [2, 3, 1, 1, 4]`: `farthest` goes 2, then 4 (from index 1), and no index is ever beyond
it, so the answer is `True`.

## Complexity

- **Time:** O(n). One pass.
- **Space:** O(1).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Backtracking: try every jump recursively | exponential | O(n) | Hopeless on `[5, 4, 3, 2, 1, 0, 0]`-style inputs |
| DP: `can[i]` = some reachable `j < i` covers `i` | O(n²) | O(n) | About 5 billion steps for 100,000 elements |
| Greedy from the back: move a `goal` index left whenever `i + nums[i] >= goal`; answer is `goal == 0` | O(n) | O(1) | Equally good; some find it easier to prove |
| Greedy from the front (this one) | O(n) | O(1) | |

## Common mistakes

- Returning `False` as soon as a `0` appears. A zero only hurts if you cannot jump over it
  (`[2, 0, 0]` is `True`), and a zero on the last index never matters.
- Skipping the `i > farthest` check and letting unreachable indices extend the reach. For
  `[0, 2, 0]`, index 1 "could" reach the end, but you can never stand on it.
- Always taking the longest jump. In `[2, 5, 0, 0]` the long jump from index 0 lands on a zero;
  the short one wins. Track the best reach over *all* reachable indices instead of simulating
  one route.
- Treating `nums[i]` as an exact jump length rather than a maximum.

## Pattern takeaway

**When reachability is monotone (reaching `k` implies reaching everything before it), replace
the whole DP table with a single frontier.** Jump Game II is the same sweep with a counter for
how many times the frontier had to be extended.
