# Explanation: 14. Longest Repeating Character Replacement

## Intuition

Judge a window instead of choosing replacements. To make a window one repeated letter as
cheaply as possible, keep its most common letter and replace all the others. That costs

```
window length - count of the most common letter
```

replacements. The window is *valid* when this cost is at most `k`, and the answer is the length
of the longest valid window. Longest-valid-window is the standard sliding window: grow on the
right, shrink on the left when invalid.

## Approach

1. `count` maps letters to how often they occur inside the window. `left = 0`.
2. For each `right`:
   - add `s[right]` to `count`;
   - if `(right - left + 1) - max_count > k`, remove `s[left]` from `count` and move `left`
     forward by one;
   - update `best` with the window length.
3. Return `best`.

**What is `max_count`?** The straightforward version uses `max(count.values())`, the true
most-common count of the current window, and shrinks with a `while` loop. That is O(26 · n) and
perfectly acceptable.

The reference uses a well-known refinement: `max_count` is the largest count of any letter in
*any window seen so far*, and it is never decreased. Why that still gives the right answer:

- The window never shrinks. Each step adds one letter on the right and removes at most one on
  the left, so its length stays the same or grows by one. `best` is just the largest length
  reached.
- Nothing is missed. `max_count` is never *smaller* than the true most-common count of the
  current window, so a window that is genuinely valid always passes the test and is allowed to
  grow.
- Nothing wrong is counted. `max_count` can be *larger* than the true count (stale), but that
  cannot make the window grow. Once the window has had to slide, its length is exactly
  `max_count + k`, so it can only get longer when `max_count` goes up. That happens only when
  some letter's real count in the current window sets a new record, and at that step the test
  uses a true count: the longer window really is valid.

## Walkthrough

`s = "AABABBA"`, `k = 1`

| right | letter | count after adding | max_count | length − max_count | action | window | best |
|-------|--------|--------------------|-----------|--------------------|--------|--------|------|
| 0 | A | A1 | 1 | 0 | ok | `A` | 1 |
| 1 | A | A2 | 2 | 0 | ok | `AA` | 2 |
| 2 | B | A2 B1 | 2 | 1 | ok | `AAB` | 3 |
| 3 | A | A3 B1 | 3 | 1 | ok | `AABA` | 4 |
| 4 | B | A3 B2 | 3 | 2 | drop `s[0]` | `ABAB` | 4 |
| 5 | B | A2 B3 | 3 | 2 | drop `s[1]` | `BABB` | 4 |
| 6 | A | A2 B3 | 3 | 2 | drop `s[2]` | `ABBA` | 4 |

Answer: 4. After index 3 the window just slides along at length 4, waiting for a letter count
of 4 that never comes.

## Complexity

- **Time:** O(n). One pass with O(1) work per character (O(26 · n) if you recompute the max).
- **Space:** O(1): at most 26 counters.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| From every start, extend while the window is valid | O(n²) | O(26) | Times out when valid windows are long |
| For each of the 26 letters: longest window with at most `k` other letters | O(26 · n) | O(1) | Simple and correct; 26 easy passes |
| One window, recompute `max(count.values())` | O(26 · n) | O(26) | The version to write first |
| One window, running `max_count` (this one) | O(n) | O(26) | |

## Common mistakes

- Returning `most common count + k` for the whole string. The answer is about one window, and it
  can never exceed `len(s)` (`"AAAA"`, `k = 2` → 4).
- Assuming the letter to keep is the first letter of the window. In `"ABBB"` with `k = 1` you
  keep `B` and replace the leading `A`.
- Forgetting to decrease the count of the letter that leaves on the left.
- Decreasing `max_count` when shrinking and getting it wrong. Either recompute it honestly from
  the counts, or never decrease it; a half-updated value is the bug.
- Window length off by one: `right - left + 1`.

## Pattern takeaway

**Turn "apply up to k edits" into a validity test on a window: cost(window) <= k.** Here the
cost is `length - most common count`. Once validity can be maintained while elements enter and
leave, the longest-valid-window template does the rest.
