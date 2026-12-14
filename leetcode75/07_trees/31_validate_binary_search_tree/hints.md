# Hints: 31. Validate Binary Search Tree

Open one at a time (click in Markdown preview, or `./lc hint 31`).

<details>
<summary>Hint 1</summary>

Comparing each node with its two children is not enough: the third example passes that test
and is still invalid. A node restricts its *whole* subtree. When you walk down to the 3, which
ancestors have something to say about the values allowed there?

</details>

<details>
<summary>Hint 2</summary>

Give every node an allowed range `(low, high)` that it inherits from its ancestors. Going left
lowers the upper limit; going right raises the lower limit. (A second way: an inorder traversal
of a valid BST lists the values in strictly increasing order.)

</details>

<details>
<summary>Hint 3</summary>

`valid(node, low, high)`: an empty node is valid. Otherwise the value must be strictly greater
than `low` and strictly less than `high`; then check the left child with `(low, node.val)` and
the right child with `(node.val, high)`. Start with "no limit" on both sides, using `None` or
infinity rather than the smallest and largest 32-bit numbers, because nodes may hold those.

</details>
