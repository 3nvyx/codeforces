# Hints: 34. Binary Tree Maximum Path Sum

Open one at a time (click in Markdown preview, or `./lc hint 34`).

<details>
<summary>Hint 1</summary>

Every path has exactly one highest node, the one closest to the root. From there the path goes
down into the left subtree, down into the right subtree, both, or neither. If you fix the
highest node, what is the best path that "turns" there?

</details>

<details>
<summary>Hint 2</summary>

Use a post-order DFS that returns, for each node, the best sum of a path that **starts at that
node and only goes down**. A child whose best downward sum is negative is not worth visiting:
count it as 0. The answer to the whole problem is tracked separately, in a variable outside
the recursion, because it is not the same thing as the value you return.

</details>

<details>
<summary>Hint 3</summary>

`gain(node)`: for `None` return 0. Let `left = max(gain(node.left), 0)` and
`right = max(gain(node.right), 0)`. The best path turning at this node is
`node.val + left + right`: compare it with the best seen so far. Then return
`node.val + max(left, right)`, since a path that continues up to the parent can only keep one
side. Start "best so far" at the root's value (or minus infinity), not at 0.

</details>
