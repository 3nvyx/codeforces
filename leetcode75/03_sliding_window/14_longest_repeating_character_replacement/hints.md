# Hints: 14. Longest Repeating Character Replacement

Open one at a time (click in Markdown preview, or `./lc hint 14`).

<details>
<summary>Hint 1</summary>

Do not think about which positions to replace. Look at one fixed substring and ask: can it be
turned into a single repeated letter with at most `k` replacements? The cheapest way is to keep
its most common letter and replace everything else. How many replacements is that?

</details>

<details>
<summary>Hint 2</summary>

A window is valid when `window length - count of its most common letter <= k`. Use a sliding
window with a count per letter (a dict, or a list of 26 numbers). Adding a letter on the right
can break validity; removing letters on the left repairs it.

</details>

<details>
<summary>Hint 3</summary>

For each `right`: add `s[right]` to the counts. While
`(right - left + 1) - max(counts) > k`, decrease the count of `s[left]` and move `left` forward.
Then the window is valid: update the best length. Taking `max` over at most 26 counts each step
is fine. (Optional refinement: you can keep the largest count ever seen in a variable instead of
recomputing the max; `explanation.md` shows why that is still correct.)

</details>
