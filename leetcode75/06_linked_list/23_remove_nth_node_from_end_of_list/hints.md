# Hints: 23. Remove Nth Node From End of List

Open one at a time (click in Markdown preview, or `./lc hint 23`).

<details>
<summary>Hint 1</summary>

To unlink a node you need the node *before* it, so the real target is the node `n + 1` places
from the end. The obvious plan is two passes: count the nodes, then walk to the right spot.
That works. To do it in one pass, ask: if one pointer were already exactly `n` nodes ahead of
another, where would the trailing pointer be when the leading one reaches the last node?

</details>

<details>
<summary>Hint 2</summary>

Use two pointers with a fixed gap of `n` nodes between them, moved together. Also put a dummy
node in front of the head and start both pointers there. Then "remove the first node" is no
longer a special case, because even the head has a node before it.

</details>

<details>
<summary>Hint 3</summary>

Create `dummy` with `dummy.next = head`; set `slow = fast = dummy`. Advance `fast` exactly `n`
times. Then advance both pointers together until `fast` is on the last node (`fast.next` is
`None`). Now `slow` is just before the node to remove: set `slow.next = slow.next.next`.
Return `dummy.next` (not `head`, which may be the node you removed).

</details>
