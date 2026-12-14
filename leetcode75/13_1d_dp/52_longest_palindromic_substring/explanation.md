# Explanation: 52. Longest Palindromic Substring

## Intuition

A string is a palindrome exactly when its first and last characters are equal **and** the part
between them is a palindrome. Read from the inside out, that says: a palindrome grows from its
centre, one matching pair at a time, and the moment a pair does not match, no larger palindrome
with that centre can exist.

So for each possible centre, grow as far as the characters allow. The widest result over all
centres is the answer. Nothing is missed, because every palindromic substring has a centre and
the expansion from that centre passes through it.

## Approach

1. Track the best window as `best_start`, `best_len` (start with length 1: any single character).
2. `expand(left, right)`: while both indices are in range and `s[left] == s[right]`, do
   `left -= 1; right += 1`. Afterwards the palindrome found is `s[left + 1 : right]`, of length
   `right - left - 1`. Update the best window if this one is longer.
3. For every index `i`: `expand(i, i)` (odd length) and `expand(i, i + 1)` (even length).
4. Return `s[best_start : best_start + best_len]`.

Storing indices instead of slicing inside the loop avoids building a new string on every
improvement.

## Walkthrough

`s = "cbbd"`

| Centre | Start (left, right) | Expansion | Palindrome | Best so far |
|--------|--------------------|-----------|------------|-------------|
| on `c` | (0, 0) | c=c ✓ → (-1, 1) stop | `"c"` | `"c"` |
| between c, b | (0, 1) | c≠b stop | none | `"c"` |
| on first `b` | (1, 1) | b=b ✓ → (0, 2): c≠b stop | `"b"` | `"c"` |
| between b, b | (1, 2) | b=b ✓ → (0, 3): c≠d stop | `"bb"` | `"bb"` |
| on second `b` | (2, 2) | b=b ✓ → (1, 3): b≠d stop | `"b"` | `"bb"` |
| between b, d | (2, 3) | b≠d stop | none | `"bb"` |
| on `d` | (3, 3) | d=d ✓ → (2, 4) stop | `"d"` | `"bb"` |

Answer: `"bb"`, found only by an even (between-characters) centre.

## Complexity

- **Time:** O(n²). There are 2n − 1 centres and each expansion takes at most n/2 steps. The
  worst case is a string of one repeated character.
- **Space:** O(1) besides the returned substring.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Check every substring, character by character | O(n³) | O(1) | Too slow: the 1000 × `"a"` test has a 1-second limit and this needs more |
| DP table `pal[i][j] = s[i] == s[j] and pal[i+1][j-1]` | O(n²) | O(n²) | Passes; fill by increasing length, or `i` from high to low |
| Expand around centre (this one) | O(n²) | O(1) | Same time as the table, no memory |
| Manacher's algorithm | O(n) | O(n) | Reuses mirror information; rarely expected in interviews |

The table is why this problem is filed under dynamic programming: `pal[i][j]` depends on the
smaller interval `pal[i+1][j-1]`. Expanding around a centre walks the same dependency chain from
the inside out without storing it. (A brute force that leans on C-speed slicing, `t == t[::-1]`,
is still O(n³) but can slip under the limit at n = 1000. Do not rely on that anywhere else.)

## Common mistakes

- Handling only odd-length palindromes. `"cbbd"` and `"abba"` need the between-characters centre.
- Off-by-one after the loop. The pointers stop one step **past** the palindrome on each side:
  the slice is `s[left + 1 : right]`, not `s[left : right + 1]`.
- Reversing `s` and taking the longest common substring. `"abacdfgdcaba"` has `"abacd"` in common
  with its reverse, which is not a palindrome.
- Confusing substring with subsequence. The answer must be contiguous.
- Returning the length instead of the string.

## Pattern takeaway

**Palindromes are defined by their centre.** "Expand around every centre, odd and even" solves
longest-palindrome and count-palindromes (problem 53) in O(n²) with no extra memory. The DP view
of the same fact, an interval answer built from the interval one step inside it, is the starting
point for interval DP problems such as longest palindromic *subsequence*.
