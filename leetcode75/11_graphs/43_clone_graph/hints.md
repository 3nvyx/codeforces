# Hints: 43. Clone Graph

Open one at a time (click in Markdown preview, or `./lc hint 43`).

<details>
<summary>Hint 1</summary>

Copying one node is easy: `Node(node.val)`. The hard part is the edges. Graphs have cycles, so
while copying node 1 you reach node 2, and while copying node 2 you come back to node 1. When that
happens you must reuse the copy of node 1 you already made, not create another one (and not loop
forever). What do you need to remember to make that possible?

</details>

<details>
<summary>Hint 2</summary>

Keep a dictionary from each **original** node to its **copy**. `Node` objects are hashable, so
they work as dictionary keys directly. The dictionary also tells you which nodes you have already
visited, so one structure does both jobs during a DFS or BFS.

</details>

<details>
<summary>Hint 3</summary>

Handle `None` first. Create the copy of the start node, store it in the dictionary and put the
start node in a queue. While the queue is not empty, pop an original node and go through its
neighbours: if a neighbour has no copy yet, create one, store it and enqueue the neighbour. Then,
in every case, append the neighbour's copy to the `neighbors` list of the popped node's copy.
Finally return the copy of the start node.

</details>
