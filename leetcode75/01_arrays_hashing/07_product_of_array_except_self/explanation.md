# Explanation: 07. Product of Array Except Self

## Intuition

Leaving out one element cuts the array into a left part and a right part:

```
answer[i] = (product of nums[0 .. i-1]) * (product of nums[i+1 .. n-1])
                    prefix                         suffix
```

Neighbouring prefixes differ by a single multiplication, so all prefixes can be computed in one
left-to-right sweep. Same for suffixes, right to left. No division, and zeros need no special
treatment because they are simply multiplied in like any other number.

## Approach

1. `answer = [1] * n`.
2. Sweep left to right with `prefix = 1`. At each `i`: store `answer[i] = prefix`, then
   `prefix *= nums[i]`. (Store first, multiply second: the prefix must not include `nums[i]`.)
3. Sweep right to left with `suffix = 1`. At each `i`: `answer[i] *= suffix`, then
   `suffix *= nums[i]`.
4. Return `answer`.

The product of zero numbers is 1 (the "empty product"). That is why both running values start at
1, and why the first and last positions come out right without special cases.

## Walkthrough

`nums = [1, 2, 3, 4]`

| i | nums[i] | after pass 1 (left products) | suffix before | after pass 2 |
|---|---------|------------------------------|---------------|--------------|
| 0 | 1 | 1 | 24 | 24 |
| 1 | 2 | 1 | 12 | 12 |
| 2 | 3 | 2 | 4 | 8 |
| 3 | 4 | 6 | 1 | 6 |

Pass 2 runs bottom to top in this table: at `i = 3` suffix is 1, at `i = 2` it is 4, and so on.

## Complexity

- **Time:** O(n). Two passes.
- **Space:** O(1) extra. The output list is required anyway and is not counted.

## Other approaches

| Approach | Time | Extra space | Note |
|----------|------|-------------|------|
| Multiply everything else, for each i | O(n²) | O(1) | Times out on 100,000 elements |
| Total product ÷ `nums[i]` | O(n) | O(1) | Forbidden, and needs zero-counting special cases |
| Separate prefix and suffix arrays | O(n) | O(n) | Easiest to get right first; then compress it |
| Two sweeps into the output | O(n) | O(1) | The reference |

## Common mistakes

- Multiplying `nums[i]` into the running product **before** storing it, so `answer[i]` includes
  `nums[i]`.
- Starting the running product at 0 instead of 1.
- Off-by-one in the backwards loop: it must be `range(n - 1, -1, -1)` to reach index 0.
- Reaching for division and then patching zeros with special cases.

## Pattern takeaway

**Precompute running aggregates from both ends, then combine them at each position.** Prefix sums,
prefix maxima ("trapping rain water"), and prefix products are all this idea. Whenever the answer
at `i` depends on "everything before" and "everything after", think prefix and suffix.
