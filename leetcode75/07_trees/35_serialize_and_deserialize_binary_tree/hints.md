# Hints: 35. Serialize and Deserialize Binary Tree

Open one at a time (click in Markdown preview, or `./lc hint 35`).

<details>
<summary>Hint 1</summary>

Writing down the values in some traversal order is not enough: the trees `[1, 2]` and
`[1, None, 2]` both give "1, 2". The values survive, the shape is lost. What extra piece of
information would let a reader know where each subtree ends?

</details>

<details>
<summary>Hint 2</summary>

Write a marker (for example `#`) for every missing child, and put a separator (for example a
comma) between tokens so that `12` cannot be confused with `1` followed by `2`. A preorder
traversal with these markers describes exactly one tree. (Level order with markers works too.)

</details>

<details>
<summary>Hint 3</summary>

`serialize`: preorder DFS. For `None` write `#`; for a node write its value, then serialize its
left subtree, then its right subtree. Join all tokens with commas. `deserialize`: split on
commas and read the tokens one at a time, in the same order: a `#` gives `None`; a number gives
a new node whose left child is built from the following tokens and whose right child is built
from the tokens after that. An iterator over the tokens keeps track of the position for you.

</details>
