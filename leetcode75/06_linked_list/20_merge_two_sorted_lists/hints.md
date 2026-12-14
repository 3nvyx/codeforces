# Hints: 20. Merge Two Sorted Lists

Open one at a time (click in Markdown preview, or `./lc hint 20`).

<details>
<summary>Hint 1</summary>

Both lists are already sorted, so the smallest node overall is one of the two front nodes. Take
it. After that, the smallest remaining node is again one of the two fronts. You never have to
look deeper into either list.

</details>

<details>
<summary>Hint 2</summary>

Build the result by keeping a `tail` reference to its last node and attaching the smaller front
node there. The awkward part is the very first node (there is no tail yet); a throwaway *dummy*
node placed in front of the result removes that special case. At the end the real head is
`dummy.next`.

</details>

<details>
<summary>Hint 3</summary>

Create `dummy` and set `tail = dummy`. While both lists still have nodes: compare the two front
values, attach the smaller node to `tail.next`, advance that list by one, and advance `tail`.
When one list runs out, attach the whole remainder of the other with a single assignment (it is
already sorted and already linked). Return `dummy.next`.

</details>
