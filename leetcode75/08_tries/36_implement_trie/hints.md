# Hints: 36. Implement Trie (Prefix Tree)

Open one at a time (click in Markdown preview, or `./lc hint 36`).

<details>
<summary>Hint 1</summary>

Keeping the words in a list or set answers `search` well, but `startsWith` then has to look at
every stored word. Notice that "apple", "apply" and "app" all begin the same way. What if
words with a common beginning shared the storage for that beginning?

</details>

<details>
<summary>Hint 2</summary>

Build a tree in which each link is labelled with one letter. Walking down from the root and
reading the letters spells out a prefix. Each node needs two things: a dictionary from letter
to child node, and a flag saying "an inserted word ends exactly here".

</details>

<details>
<summary>Hint 3</summary>

`insert`: start at the root; for each letter, move to that child, creating it first if it does
not exist; set the flag on the node where you finish. `search` and `startsWith` do the same
walk without creating anything, and give up with `False` as soon as a letter has no child. If
the walk gets through, `startsWith` returns `True`, while `search` returns the flag of the
final node.

</details>
