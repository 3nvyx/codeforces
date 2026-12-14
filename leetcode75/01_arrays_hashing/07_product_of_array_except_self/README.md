# 07. Product of Array Except Self

**LeetCode 238** · Medium · Arrays & Hashing

## Problem

You are given a list of integers `nums`. Return a list `answer` of the same length, where
`answer[i]` is the product of every element of `nums` **except** `nums[i]`.

Two requirements make this interesting:

- The algorithm must run in O(n) time.
- Do **not** use division. (Dividing the total product by `nums[i]` also breaks when a zero is present.)

## Examples

```
Input:  nums = [1, 2, 3, 4]
Output: [24, 12, 8, 6]
        # 2*3*4, 1*3*4, 1*2*4, 1*2*3
```

```
Input:  nums = [-1, 1, 0, -3, 3]
Output: [0, 0, 9, 0, 0]
        # every product that includes the 0 is 0; only position 2 leaves it out
```

```
Input:  nums = [2, 3]
Output: [3, 2]
```

## Constraints

- `2 <= len(nums) <= 100_000`
- `-30 <= nums[i] <= 30`
- every answer fits in a 32-bit signed integer

**Follow-up:** can you use only O(1) extra space, not counting the output list?

## Your task

Fill in `Solution.productExceptSelf` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 7
```

The tests cannot see whether you divided; that part is on your honour.

Stuck? Go in this order: `./lc hint 7` → `explanation.md` → `reference.py`.
