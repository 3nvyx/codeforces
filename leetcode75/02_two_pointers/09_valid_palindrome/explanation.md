# Explanation: 09. Valid Palindrome

## Intuition

A palindrome is its own mirror image, so the first character that counts must equal the last
one that counts, the second must equal the second to last, and so on. Put a pointer at each end
and walk them towards each other, stepping over anything that is not a letter or digit. Nothing
needs to be copied or cleaned up first.

## Approach

1. `left = 0`, `right = len(s) - 1`.
2. While `left < right`:
   - if `s[left]` is not alphanumeric, move `left` right by one;
   - else if `s[right]` is not alphanumeric, move `right` left by one;
   - else compare them in lowercase. If they differ, return `False`. If they match, move both
     pointers inward.
3. The pointers met without a mismatch: return `True`.

Why it is correct: each pass either discards a character that never matters, or checks one
mirrored pair of characters that do matter. Every such pair gets checked exactly once before the
pointers meet, and a palindrome is precisely a string where all those pairs match.

## Walkthrough

`s = "A b,a"` (indices 0 to 4)

| left | right | s[left] | s[right] | action |
|------|-------|---------|----------|--------|
| 0 | 4 | `A` | `a` | both count, `a == a` → move both |
| 1 | 3 | space | `,` | left does not count → `left = 2` |
| 2 | 3 | `b` | `,` | right does not count → `right = 2` |
| 2 | 2 | | | pointers met → `True` |

## Complexity

- **Time:** O(n). Every step moves at least one pointer, and together they travel n positions.
- **Space:** O(1). Two indices, no copy of the string.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Build the cleaned string, compare with its reverse | O(n) | O(n) | `t = [c.lower() for c in s if c.isalnum()]`, then `t == t[::-1]`. Short and fine in practice |
| Two pointers (this one) | O(n) | O(1) | What an interviewer usually wants to see |

## Common mistakes

- Using `isalpha()` instead of `isalnum()`: digits count too, so `"0P"` must be `False`.
- Forgetting to lowercase before comparing (`"aA"` is a palindrome).
- Skipping symbols with an inner `while not s[left].isalnum(): left += 1` that has no
  `left < right` guard. On a string made only of symbols the pointer runs off the end and you
  get an `IndexError`.
- Cleaning with the regex `\W`: it treats the underscore as a word character and keeps it.

## Pattern takeaway

**Comparing a sequence with its mirror image → two pointers converging from the ends.** When
some elements "do not count", skip them at the pointer instead of building a filtered copy.
