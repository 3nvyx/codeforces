# Hints: 29. Lowest Common Ancestor of a Binary Search Tree

Open one at a time (click in Markdown preview, or `./lc hint 29`).

<details>
<summary>Hint 1</summary>

You do not need to search for `p` and `q`. Stand on the root and compare its value with
`p.val` and `q.val`. Because this is a BST, those two comparisons tell you which side each of
them is on.

</details>

<details>
<summary>Hint 2</summary>

At any node there are three cases. Both values are smaller than the node: the answer is
somewhere in the left subtree. Both are larger: it is in the right subtree. Anything else (one
on each side, or the node *is* `p` or `q`): what does that tell you about this node?

</details>

<details>
<summary>Hint 3</summary>

Start at the root and loop. If both `p.val` and `q.val` are less than the current value, move
to the left child. If both are greater, move to the right child. Otherwise stop and return the
current node. No recursion and no extra memory needed.

</details>
