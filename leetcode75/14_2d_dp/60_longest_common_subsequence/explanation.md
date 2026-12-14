# Explanation: 60. Longest Common Subsequence

## Intuition

Let `lcs(i, j)` be the answer for the prefixes `text1[:i]` and `text2[:j]`. Look at their last
characters, `a = text1[i-1]` and `b = text2[j-1]`.

- **`a == b`.** Some longest common subsequence ends with this matching pair. (If a best one did
  not use both, you could swap its last character for this pair without making it shorter.)
  Remove the pair from both strings and what is left is a longest common subsequence of the
  shorter prefixes: `lcs(i, j) = lcs(i-1, j-1) + 1`.
- **`a != b`.** They cannot both be the final character of the common subsequence, so at least
  one of them is unused. Drop `a` or drop `b` and keep the better result:
  `lcs(i, j) = max(lcs(i-1, j), lcs(i, j-1))`.

If either prefix is empty the answer is 0.

Two indices identify a subproblem, so the table has two dimensions.

## Approach

1. `previous = [0] * (len(text2) + 1)`: the table row for an empty prefix of `text1`.
2. For each character `ch1` of `text1`, build `current` starting with `[0]`. For each position
   `j` and character `ch2` of `text2`:
   - match → append `previous[j] + 1` (the diagonal cell plus one);
   - otherwise → append `max(previous[j + 1], current[j])` (cell above, cell to the left).
3. `previous = current`. After the last row, return `previous[-1]`.

In full-table terms `previous` is row `i - 1` and `current` is row `i`; index `j + 1` in either
list is "the first `j + 1` characters of `text2`".

## Walkthrough

`text1 = "abcde"`, `text2 = "ace"`. Rows are prefixes of `text1`, columns prefixes of `text2`.

|         | `""` | `a` | `ac` | `ace` |
|---------|------|-----|------|-------|
| `""`    | 0 | 0 | 0 | 0 |
| `a`     | 0 | **1** | 1 | 1 |
| `ab`    | 0 | 1 | 1 | 1 |
| `abc`   | 0 | 1 | **2** | 2 |
| `abcd`  | 0 | 1 | 2 | 2 |
| `abcde` | 0 | 1 | 2 | **3** |

Bold cells are matches (diagonal + 1): `a/a`, `c/c`, `e/e`. Every other cell copies the larger
of the cell above and the cell to the left. Answer: 3.

## Complexity

With `m = len(text1)` and `n = len(text2)`:

- **Time:** O(m·n). One comparison per table cell; 1,000,000 cells at the limits.
- **Space:** O(n) with two rows (O(m·n) for the full table, which you need only if you want to
  reconstruct the subsequence itself by walking back from the bottom-right cell).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Plain recursion | O(2^(m+n)) | O(m + n) | Two branches at every mismatch: never finishes on long inputs |
| Recursion + memo on `(i, j)` | O(m·n) | O(m·n) | Passes; slower in Python (function calls) and the recursion can be `m + n` deep |
| Full table | O(m·n) | O(m·n) | Easiest to draw and debug |
| Two rows (this one) | O(m·n) | O(n) | |

All O(m·n) versions pass the tests. The large tests keep `len(text1) + len(text2)` at 1,800 or
less, so a memoized recursion stays under 2,000 nested calls.

## Common mistakes

- Solving longest common **substring** instead (resetting to 0 on a mismatch). A subsequence may
  skip characters: `"abcdef"` and `"acf"` → 3.
- Counting shared letters without regard to order: `"ab"` and `"ba"` → 1, not 2.
- On a match, taking `max(up, left) + 1` instead of `diagonal + 1`. That lets one character of
  one string match two characters of the other.
- Off-by-one between string indices and table indices: `table[i][j]` describes prefixes of
  length `i` and `j`, so it compares `text1[i-1]` with `text2[j-1]`.
- Building the table with `[[0] * (n + 1)] * (m + 1)`. That makes `m + 1` references to the same
  row. Use a list comprehension: `[[0] * (n + 1) for _ in range(m + 1)]`.

## Pattern takeaway

**Two-sequence DP:** index the table by a prefix of each input, and decide each cell from the
pair of last characters: match → diagonal, mismatch → best of dropping one side. Edit distance,
shortest common supersequence, interleaving strings and regex matching are all this table with
different rules inside the cell.
