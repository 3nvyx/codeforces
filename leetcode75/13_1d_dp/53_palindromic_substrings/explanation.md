# Explanation: 53. Palindromic Substrings

## Intuition

Every palindromic substring has exactly one centre, and stripping its outer characters leaves a
shorter palindrome with the same centre. So the palindromes around one centre form a chain:
radius 0, radius 1, radius 2, … up to the first mismatch. Once a pair of outer characters
differs, no wider substring around that centre can be a palindrome.

That means counting is just expanding: each successful expansion step **is** one palindromic
substring. Sum over all centres and every palindrome is counted exactly once.

## Approach

1. A string of length n has 2n − 1 centres: n on characters, n − 1 between neighbours.
2. For centre index `c` in `0 .. 2n − 2`: `left = c // 2`, `right = left + c % 2`.
   - even `c` → `left == right` (a character, odd-length palindromes);
   - odd `c` → `right == left + 1` (a gap, even-length palindromes).
3. While in bounds and `s[left] == s[right]`: `count += 1`, `left -= 1`, `right += 1`.
4. Return `count`.

## Walkthrough

`s = "aaa"`

| c | (left, right) start | Matches while expanding | Palindromes found | count |
|---|---------------------|-------------------------|-------------------|-------|
| 0 | (0, 0) | (0,0) ✓, then left = −1 | `a` | 1 |
| 1 | (0, 1) | (0,1) ✓, then left = −1 | `aa` | 2 |
| 2 | (1, 1) | (1,1) ✓, (0,2) ✓, then left = −1 | `a`, `aaa` | 4 |
| 3 | (1, 2) | (1,2) ✓, then right = 3 | `aa` | 5 |
| 4 | (2, 2) | (2,2) ✓, then right = 3 | `a` | 6 |

Answer: 6.

## Complexity

- **Time:** O(n²). 2n − 1 centres, at most n/2 steps each. A string of one repeated letter
  reaches that bound: it has n(n + 1)/2 palindromic substrings and each costs one step.
- **Space:** O(1).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Test every substring character by character | O(n³) | O(1) | Too slow: the 1000 × `"a"` test has a 1-second limit and this needs more |
| DP table `pal[i][j] = s[i] == s[j] and (j - i < 2 or pal[i+1][j-1])`, count the `True` cells | O(n²) | O(n²) | Passes; iterate `i` from the end so `pal[i+1][...]` is ready |
| Expand around centre (this one) | O(n²) | O(1) | |
| Manacher's algorithm | O(n) | O(n) | Sum of the palindrome radii; beyond what interviews expect |

## Common mistakes

- Counting only odd-length palindromes (centres on characters). `"abba"` → 6, not 4.
- Counting distinct strings. `"aaa"` has 6 palindromic substrings, not 3.
- In the DP table, filling `i` in increasing order, so `pal[i+1][j-1]` is read before it is
  computed.
- Forgetting the `j - i < 2` base case in the table (lengths 1 and 2 have no inner interval).

## Pattern takeaway

**Count by centre.** When every object you count (here: a palindrome) extends a smaller object
of the same kind, enumerate the smallest ones and grow them; each growth step costs O(1). This
is the same expansion as Longest Palindromic Substring (problem 52), keeping a counter instead
of a maximum.
