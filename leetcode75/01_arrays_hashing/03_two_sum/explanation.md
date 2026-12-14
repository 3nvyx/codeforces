# Explanation: 03. Two Sum

## Intuition

For any element `x`, its partner is forced: it must be `target - x`. So instead of searching for a
*pair*, search for a single known *value* among the numbers already passed. A dictionary makes that
search O(1).

## Approach

1. Keep a dictionary `index_of`: value → index, for every element seen so far.
2. For each index `i` with value `x`:
   - compute `need = target - x`;
   - if `need` is in `index_of`, the pair is `[index_of[need], i]`: return it;
   - otherwise store `index_of[x] = i`.

Because you look only at *earlier* elements, each pair is examined once: when you stand on its
later element, the earlier one is already in the dictionary.

## Walkthrough

`nums = [3, 2, 4]`, `target = 6`

| i | x | need | index_of before | action |
|---|---|------|-----------------|--------|
| 0 | 3 | 3 | `{}` | not found → store `{3: 0}` |
| 1 | 2 | 4 | `{3: 0}` | not found → store `{3: 0, 2: 1}` |
| 2 | 4 | 2 | `{3: 0, 2: 1}` | found at index 1 → return `[1, 2]` |

At `i = 0` the needed value is 3 itself, but the dictionary is still empty, so the element is not
paired with itself. That is exactly why the check comes before the store.

## Complexity

- **Time:** O(n). One pass, O(1) average work per element.
- **Space:** O(n) for the dictionary.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Check every pair | O(n²) | O(1) | Times out on the large test |
| Sort (keeping original indices), then two pointers | O(n log n) | O(n) | Works; this is the right tool when the input is *already* sorted (LeetCode 167) |
| One-pass dictionary | O(n) | O(n) | The expected answer |

## Common mistakes

- Storing `x` before checking for `need`. With `nums = [3, 2, 4]`, `target = 6` you would find
  the 3 you just stored and return `[0, 0]`.
- Building the whole dictionary first and then forgetting to check `index_of[need] != i`.
- Returning the values instead of the indices.
- Worrying about duplicates overwriting each other in the dictionary. It is harmless: if two equal
  values form the answer, the second one finds the first before overwriting it.

## Pattern takeaway

**"Find two things that combine to a target" → store what you have seen, look up the complement.**
You will reuse this in 3Sum (problem 10, combined with sorting) and in many prefix-sum problems.
