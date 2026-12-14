# Hints: 28. Subtree of Another Tree

Open one at a time (click in Markdown preview, or `./lc hint 28`).

<details>
<summary>Hint 1</summary>

You already know how to decide whether two trees are identical (problem 27, Same Tree). The
only open question is *where* in `root` the identical copy might start. How many candidate
starting points are there?

</details>

<details>
<summary>Hint 2</summary>

Every node of `root` is a candidate. Use two separate recursive functions: one walks over the
nodes of `root`, the other is the Same Tree check that compares the candidate's subtree with
`subRoot`. Do not mix the two.

</details>

<details>
<summary>Hint 3</summary>

`isSubtree(root, subRoot)`: if `root` is `None`, return `False`. If the tree under `root` is the
same as `subRoot`, return `True`. Otherwise the answer is "it is a subtree of `root.left`, or it
is a subtree of `root.right`", always with the *whole* `subRoot`.

</details>
