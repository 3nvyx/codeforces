# Hints: 13. Longest Substring Without Repeating Characters

Open one at a time (click in Markdown preview, or `./lc hint 13`).

<details>
<summary>Hint 1</summary>

Suppose `s[left..right]` has no repeats and the next character `c` is already inside it. No
substring that starts at `left` can grow any further. In fact every start position up to and
including the earlier `c` is finished, because any substring from there to the new `c` contains
`c` twice. Where is the first start position that still has a future?

</details>

<details>
<summary>Hint 2</summary>

This is a sliding window. Move `right` forward one character at a time and keep the window
repeat-free by moving `left` forward when needed. To know what is inside the window use a set,
or better, a dict that maps each character to the index where it was last seen.

</details>

<details>
<summary>Hint 3</summary>

Keep `last_seen` (character → latest index) and `left = 0`. For each `right`, with
`c = s[right]`: if `c` is in `last_seen` **and** `last_seen[c] >= left`, the earlier copy is
inside the window, so set `left = last_seen[c] + 1`. Then store `last_seen[c] = right` and
update the best length with `right - left + 1`. The `>= left` test matters: an old copy that is
already outside the window must not pull `left` backwards.

</details>
