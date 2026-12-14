# 02 · Two Pointers

## The pattern

Keep two indices into the same sequence and move them by a rule, so that every move rules out a
whole batch of candidates for good. One coordinated pass replaces the nested loop that tries
every pair: O(n²) becomes O(n).

The hard part is never the loop. It is the argument for *why it is safe to move this pointer*:
"everything I am skipping cannot be part of a better answer".

## Reach for it when

- the input is sorted (or you are allowed to sort it) and you want a pair or triple with a
  target sum
- you are comparing a sequence with its own mirror image (palindromes, reversing in place)
- the answer is a pair of positions and you can argue which end is safe to give up
- the problem asks for O(1) extra space

## Templates

```python
# 1. Converge from both ends
left, right = 0, len(a) - 1
while left < right:
    if should_move_left(a, left, right):
        left += 1
    else:
        right -= 1

# 2. Pair with a target sum in a SORTED list
left, right = 0, len(a) - 1
while left < right:
    total = a[left] + a[right]
    if total == target:
        return [left, right]
    if total < target:
        left += 1          # need a bigger sum: only moving left can raise it
    else:
        right -= 1         # need a smaller sum

# 3. Fix one element, two-pointer the rest (3Sum), skipping equal values
a.sort()
for i in range(len(a) - 2):
    if i > 0 and a[i] == a[i - 1]:
        continue           # same first value as the previous round
    left, right = i + 1, len(a) - 1
    while left < right:
        ...

# 4. Same direction: slow marks where to write, fast scans (in-place filtering)
slow = 0
for fast in range(len(a)):
    if keep(a[fast]):
        a[slow] = a[fast]
        slow += 1
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 09 | Valid Palindrome | 125 | Easy | converge from both ends, skip what does not count |
| 10 | 3Sum | 15 | Medium | sort, fix one value, two-pointer the rest, skip repeats |
| 11 | Container With Most Water | 11 | Medium | always move the shorter side inward |

## Python tools worth knowing cold

- `str.isalnum()`, `str.isalpha()`, `str.isdigit()`, `str.lower()`
- `nums.sort()` (in place) vs `sorted(nums)` (new list); both are O(n log n)
- `s[::-1]` reverses a string or list (a copy, O(n) extra space)
- swapping without a temp: `a[i], a[j] = a[j], a[i]`
- `while left < right:` stops when the pointers meet; use `<=` only if a single element still
  needs handling
