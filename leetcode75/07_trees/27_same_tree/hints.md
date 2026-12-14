# Hints: 27. Same Tree

Open one at a time (click in Markdown preview, or `./lc hint 27`).

<details>
<summary>Hint 1</summary>

Walk through both trees at the same time, always standing on matching positions. What has to be
true about the two nodes you are standing on, and then about what hangs below them?

</details>

<details>
<summary>Hint 2</summary>

Recursion on a *pair* of nodes. A pair can be in one of three situations: both are `None`,
exactly one is `None`, or both are real nodes. Decide what each situation means before writing
any code.

</details>

<details>
<summary>Hint 3</summary>

Both `None`: the same. Exactly one `None`: different. Both nodes with different values:
different. Otherwise the answer is "the two left subtrees are the same **and** the two right
subtrees are the same".

</details>
