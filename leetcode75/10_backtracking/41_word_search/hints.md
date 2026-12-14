# Hints: 41. Word Search

Open one at a time (click in Markdown preview, or `./lc hint 41`).

<details>
<summary>Hint 1</summary>

If you are standing on a cell that matches letter number `i` of the word, the rest of the task
is: "can the remaining letters be traced starting from one of my neighbours, without stepping
on any cell I have already used?" That is the same question again, one letter further along.

</details>

<details>
<summary>Hint 2</summary>

Depth-first search with backtracking. The important part is the bookkeeping of used cells: mark
a cell when you step onto it, and **unmark it when you step back**, because a different path
may need that cell later.

</details>

<details>
<summary>Hint 3</summary>

`search(r, c, i)`: return `False` if the cell is off the board, already used, or does not hold
`word[i]`. Return `True` if `i` is the last index. Otherwise mark the cell, try the four
neighbours with `i + 1`, unmark the cell, and return whether any of the four succeeded. Run
`search(r, c, 0)` from every cell of the board. Overwriting the cell with a character such as
`"#"` is a cheap way to mark it, as long as you restore it.

</details>
