# Hints: 32. Kth Smallest Element in a BST

Open one at a time (click in Markdown preview, or `./lc hint 32`).

<details>
<summary>Hint 1</summary>

Everything smaller than a node is in its left subtree, everything larger in its right subtree.
In what order do the values come out if you always handle "left subtree, then the node, then
right subtree"?

</details>

<details>
<summary>Hint 2</summary>

That order is the inorder traversal, and on a BST it visits the values from smallest to
largest. So count nodes as you visit them and stop at the `k`-th. There is no need to look at
the rest of the tree.

</details>

<details>
<summary>Hint 3</summary>

An explicit stack makes stopping early simple. Repeat: push the current node and keep moving
left until you fall off the tree; pop a node (this is the next smallest value) and decrease
`k`; if `k` is now 0, return that node's value; otherwise continue with the popped node's
right child.

</details>
