# Hints: 26. Maximum Depth of Binary Tree

Open one at a time (click in Markdown preview, or `./lc hint 26`).

<details>
<summary>Hint 1</summary>

Suppose someone told you the depth of the left subtree and the depth of the right subtree. How
would you get the depth of the whole tree from those two numbers?

</details>

<details>
<summary>Hint 2</summary>

Recursion (depth-first search): ask each child for its depth, then combine the answers at the
node. The values stored in the nodes never matter, only the shape.

</details>

<details>
<summary>Hint 3</summary>

The depth of an empty tree is 0. The depth of any other tree is 1 (for the node itself) plus the
larger of its two subtrees' depths.

</details>
