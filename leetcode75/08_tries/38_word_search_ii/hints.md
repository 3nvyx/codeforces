# Hints: 38. Word Search II

Open one at a time (click in Markdown preview, or `./lc hint 38`).

<details>
<summary>Hint 1</summary>

Running Word Search (problem 41) once per word repeats a lot of work: "oath", "oats" and "oak"
all walk the same cells for "oa" before they differ. Could a single walk over the board serve
every word that shares the letters seen so far?

</details>

<details>
<summary>Hint 2</summary>

Put all the words into a trie. Then do one depth-first search from every cell, moving through
the board and the trie at the same time: stepping onto a cell means following that letter's
child in the trie. If the trie has no such child, no word continues this way, so turn back
immediately.

</details>

<details>
<summary>Hint 3</summary>

Build the trie and store the complete word at the node where it ends. `explore(row, col, node)`:
look up the cell's letter among `node`'s children and return if it is missing. If the child
holds a word, add it to the result and erase it from the trie so it cannot be reported twice;
do **not** stop there, a longer word may continue. Mark the cell as used, explore the four
neighbours with the child node, then unmark the cell. Optional speed-up: when a trie node is
left with no children and no word, delete it from its parent.

</details>
