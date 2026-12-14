# Explanation: 02. Valid Anagram

## Intuition

An anagram keeps the letters and throws away the order. So compare the one thing that survives
shuffling: the count of each letter. Two strings are anagrams exactly when their letter counts
match.

## Approach

1. If `len(s) != len(t)`, return `False`. Strings of different length cannot have the same counts.
2. Build `count`: letter → occurrences in `s`.
3. For each letter of `t`:
   - if its count is `0` (or it was never in `s`), `t` uses that letter more often than `s`: return `False`;
   - otherwise decrement the count.
4. Return `True`.

Why step 4 is safe: the strings have the same length, and `t` never used a letter more often than
`s` has it. If `t` used some letter *less* often, it would have to use another one *more* often to
reach the same length, and step 3 would have caught that. So all counts are equal.

## Walkthrough

`s = "aab"`, `t = "abb"`

| step | letter of t | count before | action |
|------|-------------|--------------|--------|
| count s | | | `{a: 2, b: 1}` |
| 1 | `a` | `a: 2` | decrement → `a: 1` |
| 2 | `b` | `b: 1` | decrement → `b: 0` |
| 3 | `b` | `b: 0` | nothing left → `False` |

## Complexity

- **Time:** O(n). One pass over each string.
- **Space:** O(1). At most 26 keys, whatever the input size. (O(k) for an alphabet of k symbols.)

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| `sorted(s) == sorted(t)` | O(n log n) | O(n) | Shortest to write, fine in an interview if you state the cost |
| `Counter(s) == Counter(t)` | O(n) | O(1) | Same idea as the reference in one line |
| List of 26 ints indexed by `ord(ch) - ord('a')` | O(n) | O(1) | What you would write in C++ or Java |

## Common mistakes

- Comparing `set(s) == set(t)`. Sets forget counts, so `"aacc"` and `"ccac"` look equal.
- Forgetting the length check and only verifying that every letter of `t` is available in `s`;
  then `s = "ab", t = "a"` wrongly passes.
- Removing matched letters from a list (`list.remove`) for each character: correct but O(n²).

## Pattern takeaway

**When order is irrelevant, reduce each input to a frequency table and compare the tables.** The
same "signature" idea powers Group Anagrams (problem 04) and the sliding-window problems in group 03.
