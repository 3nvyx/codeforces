# Hints: 25. Invert Binary Tree

Open one at a time (click in Markdown preview, or `./lc hint 25`).

<details>
<summary>Hint 1</summary>

Look only at the root in the first example. Its two subtrees traded places as whole blocks, and
each block was itself mirrored. So the big problem contains two smaller copies of the same
problem.

</details>

<details>
<summary>Hint 2</summary>

Use recursion (depth-first search). A tree is a root plus two smaller trees: mirror the two
smaller trees, then swap them. The smallest tree, the empty one (`None`), needs no work: that is
the base case.

</details>

<details>
<summary>Hint 3</summary>

If the node is `None`, return `None`. Otherwise invert the left subtree, invert the right
subtree, attach each result on the opposite side, and return the node. Careful: read both
children before you overwrite either link (a tuple assignment does this for you).

</details>
