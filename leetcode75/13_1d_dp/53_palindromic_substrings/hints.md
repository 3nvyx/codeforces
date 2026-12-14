# Hints: 53. Palindromic Substrings

Open one at a time (click in Markdown preview, or `./lc hint 53`).

<details>
<summary>Hint 1</summary>

Testing each of the ~n²/2 substrings separately costs O(n) per test, O(n³) in total. Notice how
related the tests are: if `"bcb"` is a palindrome, then `"abcba"` is one exactly when the two
new outer characters match. Can you organise the substrings so that each test is a single
character comparison?

</details>

<details>
<summary>Hint 2</summary>

Group the substrings by their centre. From a centre, expand outwards one step at a time; every
step where the two outer characters match gives one more palindrome, and the first mismatch ends
that centre. Remember both kinds of centre: on a character (odd length) and between two
characters (even length).

</details>

<details>
<summary>Hint 3</summary>

Loop over all 2n − 1 centres. For centre number `c`, start with `left = c // 2` and
`right = left + c % 2` (equal for odd-length centres, adjacent for even-length ones). While
`left >= 0`, `right < n` and `s[left] == s[right]`: add 1 to the count, then move `left` down and
`right` up. Return the count.

</details>
