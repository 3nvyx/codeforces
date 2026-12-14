# Hints: 22. Reorder List

Open one at a time (click in Markdown preview, or `./lc hint 22`).

<details>
<summary>Hint 1</summary>

The result alternates between the first half read forwards (`L0, L1, L2, ...`) and the second
half read **backwards** (`Ln, Ln-1, ...`). Reading a singly linked list backwards is the hard
part: walking to the tail again and again costs O(n²). What could you do to the second half
once, up front, so that its nodes come out in the order you need?

</details>

<details>
<summary>Hint 2</summary>

Three building blocks you already know: find the middle of the list with slow and fast
pointers, reverse a linked list in place, and merge two lists by alternating nodes. Do them in
that order.

</details>

<details>
<summary>Hint 3</summary>

1. Start `slow` at the head and `fast` one node ahead. Move `slow` one step and `fast` two
   steps at a time until `fast` reaches the end; `slow` is then the last node of the first half.
2. Detach the second half (save `slow.next`, then set `slow.next = None`) and reverse it.
3. Walk the first half and the reversed second half together, inserting one node of the second
   half after each node of the first half, until the second half is used up. Save both `next`
   references before rewiring anything.

</details>
