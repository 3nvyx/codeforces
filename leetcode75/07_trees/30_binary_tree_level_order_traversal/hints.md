# Hints: 30. Binary Tree Level Order Traversal

Open one at a time (click in Markdown preview, or `./lc hint 30`).

<details>
<summary>Hint 1</summary>

Recursion naturally dives to the bottom of one branch first. Here you want the opposite order:
everything at distance 0 from the root, then everything at distance 1, then distance 2. Which
traversal visits nodes in order of distance?

</details>

<details>
<summary>Hint 2</summary>

Breadth-first search with a queue (`collections.deque`). The one trick: at the start of a
round, the queue holds exactly the nodes of one level, so its length tells you how many nodes
to take out before the next level begins.

</details>

<details>
<summary>Hint 3</summary>

Put the root in the queue. While the queue is not empty: remember its current length `k`,
remove exactly `k` nodes from the front, collect their values in a new list, and add each
node's existing children (left first, then right) to the back. Append the list to the result.

</details>
