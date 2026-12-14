# Explanation: 19. Reverse Linked List

## Intuition

Nothing has to move. The list `1 -> 2 -> 3` reversed is the same three nodes with every arrow
flipped: `1 <- 2 <- 3`. So walk the list once and, at each node, point its `next` at the node
you just came from.

The only danger: the moment you overwrite `node.next`, the rest of the list becomes unreachable
unless you saved it first. That is why the loop juggles three references: the previous node,
the current node, and the saved next node.

## Approach

1. `prev = None` (the new tail must point to nothing).
2. While `head` is not `None`:
   - `nxt = head.next` (save the rest of the list);
   - `head.next = prev` (flip this node's link);
   - `prev = head` (this node is now the front of the reversed part);
   - `head = nxt` (continue with the rest).
3. Return `prev`.

Invariant: before every iteration, `prev` is the head of the already-reversed part and `head`
is the head of the part still to do. Each iteration moves exactly one node from the second part
to the front of the first. When the second part is empty, `prev` is the whole list reversed.

## Walkthrough

`head = 1 -> 2 -> 3`

| step | reversed part (`prev`) | remaining part (`head`) |
|------|------------------------|-------------------------|
| start | `None` | `1 -> 2 -> 3` |
| after node 1 | `1` | `2 -> 3` |
| after node 2 | `2 -> 1` | `3` |
| after node 3 | `3 -> 2 -> 1` | `None` → stop |

Return `prev`: `3 -> 2 -> 1`.

## Complexity

- **Time:** O(n). Each node is visited once.
- **Space:** O(1). Three references, whatever the length.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Iterative link flipping (this one) | O(n) | O(1) | The standard answer |
| Recursive: reverse the rest, then hook the current node onto its end (`head.next.next = head; head.next = None`) | O(n) | O(n) call stack | Elegant, often asked as a follow-up; recursion depth equals the list length |
| Copy values into a Python list and rebuild | O(n) | O(n) | Works, but dodges the pointer manipulation the problem is about |

## Common mistakes

- Overwriting `head.next` before saving it, which cuts off the rest of the list.
- Returning `head` at the end. After the loop `head` is `None`; the new head is `prev`.
- Starting with `prev = head` instead of `None`. The old first node must end up pointing to
  `None`, otherwise the list has a two-node cycle at its tail.
- In the recursive version, forgetting `head.next = None`, which also leaves a cycle.

## Pattern takeaway

**Save, rewire, advance.** Almost every linked list problem is some arrangement of those three
moves, and in-place reversal is a building block you will reuse directly (Reorder List, and any
"reverse part of a list" problem).
