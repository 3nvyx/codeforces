# Hints: 24. Merge k Sorted Lists

Open one at a time (click in Markdown preview, or `./lc hint 24`).

<details>
<summary>Hint 1</summary>

With two lists, the next node of the result is the smaller of the two front nodes. With `k`
lists it is the smallest of the `k` front nodes. Scanning all `k` fronts for every output node
costs O(k) each time, O(N · k) in total, which is too slow when `k` is in the tens of
thousands. You need a way to get "the smallest of the current fronts" quickly, while fronts
keep being replaced.

</details>

<details>
<summary>Hint 2</summary>

A min-heap (`heapq`) gives you the smallest item in O(log k) and accepts a new item in
O(log k). Keep one entry per list in the heap: its current front node. One catch in Python:
heap entries are compared as tuples, and two entries with equal values would go on to compare
the `ListNode` objects, which fails. Put a unique integer (the list's index) between the value
and the node.

</details>

<details>
<summary>Hint 3</summary>

Push `(node.val, i, node)` for the head of every non-empty list `i`. Use a dummy node and a
`tail` pointer for the result. While the heap is not empty: pop the smallest entry, attach its
node at the tail, and if that node has a successor, push `(successor.val, i, successor)`.
Return `dummy.next`. (Alternative: merge the lists in pairs, round after round, with your
two-list merge from problem 20 until one list is left.)

</details>
