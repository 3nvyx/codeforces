# Hints: 15. Minimum Window Substring

Open one at a time (click in Markdown preview, or `./lc hint 15`).

<details>
<summary>Hint 1</summary>

Fix where the window ends and think about where it should start. If `s[left..right]` covers
`t`, making it longer on the left never helps; you want the *largest* `left` that still covers
`t`. And when `right` moves forward, that best `left` can only stay or move forward too. Two
edges that both only move forward: what pattern is that?

</details>

<details>
<summary>Hint 2</summary>

Sliding window with character counts. Count what `t` needs (`collections.Counter(t)`). The
expensive part is asking "does the window cover `t`?" at every step, so do not recompute it:
keep one number that says how many required characters are still missing, and update it when a
character enters or leaves the window.

</details>

<details>
<summary>Hint 3</summary>

`need[c]` = how many more of `c` the window must gain (it may go negative: a surplus), and
`missing = len(t)`. For each `right`: if `need[s[right]] > 0`, decrease `missing`; then decrease
`need[s[right]]`. While `missing == 0`: the window covers `t`, so record it if it is the
shortest so far; then give back `s[left]` (increase its `need`; if that becomes positive,
increase `missing`) and move `left` forward. At the end return the recorded window, or `""` if
none was ever recorded.

</details>
