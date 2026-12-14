# Hints: 60. Longest Common Subsequence

Open one at a time (click in Markdown preview, or `./lc hint 60`).

<details>
<summary>Hint 1</summary>

Compare the **last characters** of the two strings. If they are equal, what can you say about
the longest common subsequence in terms of the two strings with that character removed? If they
differ, at least one of the two last characters is not part of the answer. Which smaller
problems does that leave?

</details>

<details>
<summary>Hint 2</summary>

Define `lcs(i, j)` = the answer for the first `i` characters of `text1` and the first `j`
characters of `text2`. There are only `(len(text1) + 1) × (len(text2) + 1)` such pairs. Store
them in a 2-D table (dynamic programming) instead of recursing, which would solve the same
pairs again and again.

</details>

<details>
<summary>Hint 3</summary>

Make a table with `len(text1) + 1` rows and `len(text2) + 1` columns, all 0 (row 0 and column 0
mean "empty prefix"). For `i` from 1 and `j` from 1: if `text1[i-1] == text2[j-1]`, set
`table[i][j] = table[i-1][j-1] + 1`; otherwise set it to
`max(table[i-1][j], table[i][j-1])`. The answer is the bottom-right cell. Each row only reads
the row above, so two rows are enough.

</details>
