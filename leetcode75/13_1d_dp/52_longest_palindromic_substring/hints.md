# Hints: 52. Longest Palindromic Substring

Open one at a time (click in Markdown preview, or `./lc hint 52`).

<details>
<summary>Hint 1</summary>

Checking every substring means about n²/2 substrings and up to n comparisons for each: O(n³).
Look at how a palindrome is built instead. If you peel the first and last character off a
palindrome, what is left? Turn that around: how can you grow a palindrome from a smaller one?

</details>

<details>
<summary>Hint 2</summary>

Every palindrome has a centre and is symmetric around it. Pick a centre and expand outwards with
two pointers for as long as the characters on both sides match. There are two kinds of centre:
on a character (odd lengths, like `"aba"`) and between two characters (even lengths, like
`"abba"`).

</details>

<details>
<summary>Hint 3</summary>

For every index `i`, expand from `(i, i)` and from `(i, i + 1)`. Expansion: while `left >= 0`,
`right < n` and `s[left] == s[right]`, move `left` one step left and `right` one step right.
When the loop stops, the palindrome is `s[left + 1 : right]` (both pointers went one step too
far). Keep the longest one seen and return it. That is 2n − 1 centres with at most n steps each:
O(n²).

</details>
