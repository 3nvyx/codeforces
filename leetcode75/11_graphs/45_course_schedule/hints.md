# Hints: 45. Course Schedule

Open one at a time (click in Markdown preview, or `./lc hint 45`).

<details>
<summary>Hint 1</summary>

Draw the courses as dots and each pair `[a, b]` as an arrow `b → a` ("b unlocks a"). You can
finish everything unless some arrows form a loop. So the task is: does this directed graph
contain a cycle? Remember the graph may be in several separate pieces, and a cycle can hide in
any of them.

</details>

<details>
<summary>Hint 2</summary>

Two standard tools detect a cycle in a directed graph. (a) Topological sort with in-degrees
(Kahn's algorithm): keep removing courses with no remaining prerequisites; if some courses can
never be removed, they sit on a cycle. (b) DFS with three states per node: unvisited, on the
current path, finished. Meeting a node that is on the current path means a cycle.

</details>

<details>
<summary>Hint 3</summary>

Kahn's version: build `unlocks[b]` (list of courses that need `b`) and count for every course
how many prerequisites it has. Put all courses with count 0 in a queue. Pop a course, count it
as taken, and decrease the count of every course it unlocks; when a count drops to 0, enqueue
that course. At the end return whether the number of taken courses equals `numCourses`.

</details>
