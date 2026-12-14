# Hints: 37. Design Add and Search Words Data Structure

Open one at a time (click in Markdown preview, or `./lc hint 37`).

<details>
<summary>Hint 1</summary>

Without dots this is the `insert` and `search` of a trie (problem 36). So store the words in a
trie and think about one question only: you are standing on a trie node and the next character
of the pattern is a `.`. Which children are you allowed to move to?

</details>

<details>
<summary>Hint 2</summary>

A letter means "follow that one child". A dot means "try every child", and if one choice leads
nowhere, come back and try the next. That is a depth-first search over the trie with
backtracking, which is easiest to write as a recursive function taking a node and a position
in the pattern.

</details>

<details>
<summary>Hint 3</summary>

`match(node, i)`: if `i` has reached the end of the pattern, return whether a word ends at
`node`. If the character at `i` is a dot, return `True` if `match(child, i + 1)` succeeds for
**any** child of `node`. Otherwise look up the child for that letter: if it does not exist,
return `False`; if it does, return `match(child, i + 1)`.

</details>
