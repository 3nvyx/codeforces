# Explanation: 23. Remove Nth Node From End of List

## Intuition

You cannot count from the end of a singly linked list, but you can hold two pointers a fixed
distance apart. If `fast` is `n` nodes ahead of `slow` and you move both until `fast` stands on
the last node, then `slow` stands `n` nodes before the last one, which is exactly the node in
front of the one to remove. Unlinking is then one assignment.

Removing the head is the awkward case, because the head has no node in front of it. A dummy
node placed before the head fixes that: now every real node has a predecessor.

## Approach

1. `dummy = ListNode(0, head)`; `slow = fast = dummy`.
2. Move `fast` forward `n` times. The gap between the pointers is now `n`.
3. While `fast.next` is not `None`, move both pointers one step. `fast` ends on the last node.
4. `slow.next` is the `n`-th node from the end. Skip it: `slow.next = slow.next.next`.
5. Return `dummy.next`.

Check with positions: number the dummy 0 and the real nodes 1 to `L`. `fast` finishes at `L`,
so `slow` finishes at `L - n`. The `n`-th node from the end is number `L - n + 1`, the node
right after `slow`. When `n == L`, `slow` is still the dummy and the node removed is the head.

## Walkthrough

`head = 1 -> 2 -> 3 -> 4 -> 5`, `n = 2` (`D` is the dummy)

| phase | slow | fast |
|-------|------|------|
| start | D | D |
| advance fast twice | D | 2 |
| move both | 1 | 3 |
| move both | 2 | 4 |
| move both | 3 | 5 (last node, stop) |

`slow` is node 3, so `slow.next` (node 4) is removed: `3.next = 5`. Result
`1 -> 2 -> 3 -> 5`.

For `head = 1 -> 2`, `n = 2`: after advancing, `fast` is node 2, already the last node. `slow`
is still `D`, so `D.next = 2` and the function returns `dummy.next`, the node 2.

## Complexity

- **Time:** O(L) for a list of `L` nodes, in a single pass.
- **Space:** O(1). One dummy node and two pointers.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Two passes: count the length `L`, then walk to node `L - n` | O(L) | O(1) | Same complexity, completely acceptable; still easiest with a dummy node |
| Store all nodes in a Python list and index from the end | O(L) | O(L) | Simple, uses extra memory |
| Two pointers `n` apart (this one) | O(L) | O(1) | One pass |

## Common mistakes

- No dummy node and no special case for the head. With `n == length` there is no "node before"
  and the code either crashes on `None` or removes the wrong node (`[1, 2]`, `n = 2`).
- Returning `head`. If the head was removed, `head` is the dead node; return `dummy.next`.
- Gap off by one. `slow` must stop on the node *before* the target. Starting from the dummy,
  that means advancing `fast` exactly `n` times and stopping when `fast.next` is `None`. Looping
  `while fast:` goes one step too far and leaves `slow` on the target itself.

## Pattern takeaway

**"k-th from the end" → two pointers k apart.** And whenever the head of a list might be removed
or replaced, start from a dummy node so that the head is handled like every other node.
