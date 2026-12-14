# Explanation: 10. 3Sum

## Intuition

Fix one number `a`. The rest of the job is "find two numbers that sum to `-a`", and in a
*sorted* list that takes a single two-pointer pass. So: sort once, then run a pair search for
every choice of first number. That is n pair searches of O(n) each, O(n²) in total.

Sorting also solves the duplicate problem. Equal values sit next to each other, so "do not
start from the same value twice" is just a comparison with the neighbour.

## Approach

1. Sort `nums`.
2. For each index `i` from left to right (`nums[i]` is the smallest number of the triplet):
   - if `nums[i] > 0`, stop: three positive numbers cannot sum to zero;
   - if `nums[i] == nums[i - 1]`, skip: that first value was already handled.
3. Set `lo = i + 1` and `hi = n - 1`. While `lo < hi`, let
   `total = nums[i] + nums[lo] + nums[hi]`:
   - `total < 0`: the sum must grow, and only moving `lo` right can do that;
   - `total > 0`: move `hi` left;
   - `total == 0`: record the triplet, move both pointers inward, then keep moving `lo`
     while it is on the same value it just left.

Why the pair search misses nothing: when `total < 0`, `nums[lo]` paired with the *largest*
value still available is too small, so `nums[lo]` cannot be part of any answer with this `i`
and can be dropped. The mirror argument holds for `hi`. Each step discards one element that
provably has no partner left.

Why there are no duplicates: triplets are produced in sorted order `(first, second, third)`.
Step 2 guarantees each first value is used once, and the skip after a hit guarantees each second
value is used once per first value. The third value is then forced.

## Walkthrough

`nums = [-1, 0, 1, 2, -1, -4]` → sorted: `[-4, -1, -1, 0, 1, 2]`

| i (value) | lo (value) | hi (value) | total | action |
|-----------|------------|------------|-------|--------|
| 0 (-4) | 1 (-1) | 5 (2) | -3 | too small → `lo` right |
| 0 (-4) | 2 (-1) | 5 (2) | -3 | `lo` right |
| 0 (-4) | 3 (0)  | 5 (2) | -2 | `lo` right |
| 0 (-4) | 4 (1)  | 5 (2) | -1 | `lo` right, pointers meet |
| 1 (-1) | 2 (-1) | 5 (2) | 0  | record `[-1, -1, 2]`, move both |
| 1 (-1) | 3 (0)  | 4 (1) | 0  | record `[-1, 0, 1]`, move both, pointers cross |
| 2 (-1) | | | | same value as index 1 → skip |
| 3 (0)  | 4 (1)  | 5 (2) | 3  | too big → `hi` left, pointers meet |

Result: `[[-1, -1, 2], [-1, 0, 1]]`.

## Complexity

- **Time:** O(n²). Sorting is O(n log n); then for each of n first elements the two pointers
  travel at most n steps in total.
- **Space:** O(1) extra besides the output (ignoring what the sort uses).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Three nested loops + a set of sorted tuples | O(n³) | O(answers) | Times out on the large test |
| For each pair, look up the third value in a hash map | O(n²) | O(n) | Works, but removing duplicates needs a set of sorted tuples and careful count checks |
| Sort + two pointers (this one) | O(n²) | O(1) | Duplicates handled by skipping neighbours |

There is no known way to solve 3Sum substantially faster than O(n²), so this is the target.

## Common mistakes

- Skipping duplicates with `nums[i] == nums[i + 1]` instead of `nums[i] == nums[i - 1]`. That
  skips the *first* of a run of equal values, which loses triplets such as `[-1, -1, 2]` where
  the same value is used twice.
- After a hit, moving only one pointer, or not skipping repeated values. On `[-2, 0, 0, 2, 2]`
  that reports `[-2, 0, 2]` more than once.
- Collecting everything and removing duplicates at the end with a set, but forgetting to sort
  each triplet first (lists are not hashable either; convert to tuples).
- Forgetting to sort at all. The two-pointer step is only valid on sorted data.

## Pattern takeaway

**k-sum → sort, fix k − 2 values with loops, finish with two pointers.** And whenever the
answer must not contain duplicates, sort first and skip equal neighbours instead of
de-duplicating afterwards.
