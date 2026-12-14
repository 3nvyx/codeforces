# Hints: 19. Reverse Linked List

Open one at a time (click in Markdown preview, or `./lc hint 19`).

<details>
<summary>Hint 1</summary>

You do not need to move any values or create any nodes. Reversing a list only means that every
`next` link should point to the node that used to come *before* it. Think about one node at a
time: what should its `next` become, and what do you lose the moment you overwrite it?

</details>

<details>
<summary>Hint 2</summary>

Walk the list with two variables: the node you are on, and the node before it (`prev`, which
starts as `None`). Before you overwrite a node's `next`, save the old `next` in a temporary
variable, because it is your only way to reach the rest of the list.

</details>

<details>
<summary>Hint 3</summary>

Start with `prev = None` and `curr = head`. While `curr` is not `None`: remember `curr.next`;
set `curr.next = prev`; move `prev` to `curr`; move `curr` to the remembered node. When the loop
ends, `curr` is `None` and `prev` is the old last node, which is the new head: return `prev`.

</details>
