# Explanation: 21. Linked List Cycle

## Intuition

Send two pointers down the list, `slow` moving one node at a time and `fast` moving two.

- **No cycle:** the list ends. `fast` gets there first and hits `None`.
- **Cycle:** nobody can leave the cycle once inside. After both pointers are in it, look at the
  distance from `fast` forward to `slow` around the loop. Each step `fast` gains exactly one
  node on `slow`, so that distance shrinks by one per step: 3, 2, 1, 0. It cannot jump over
  zero. At zero they stand on the same node.

This is Floyd's cycle detection, often called "tortoise and hare".

## Approach

1. `slow = fast = head`.
2. While `fast` is not `None` and `fast.next` is not `None`:
   - `slow = slow.next`, `fast = fast.next.next`;
   - if `slow is fast`, return `True`.
3. The loop ended because `fast` reached the end: return `False`.

The loop condition checks `fast` and `fast.next` because `fast` moves two steps; both must
exist before `fast.next.next` is read. That same condition handles the empty list and the
one-node list without special cases.

## Walkthrough

`3 -> 2 -> 0 -> -4`, tail links back to index 1 (the node `2`). Positions are shown as indices.

| step | slow (index) | fast (index) | same node? |
|------|--------------|--------------|------------|
| start | 0 | 0 | (not checked) |
| 1 | 1 | 2 | no |
| 2 | 2 | 1 (2 → 3 → back to 1) | no |
| 3 | 3 | 3 (1 → 2 → 3) | yes → `True` |

Without a cycle (`1 -> 2 -> 3`): after step 1, `slow` is at index 1 and `fast` at index 2;
`fast.next` is `None`, so the loop ends and the answer is `False`.

## Complexity

- **Time:** O(n). Without a cycle, `fast` reaches the end in n/2 steps. With a cycle, `slow`
  needs at most n steps to enter it, and then `fast` catches up within one lap (at most n more
  steps).
- **Space:** O(1). Two pointers.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Remember visited nodes in a `set` | O(n) | O(n) | Simple and correct: `if node in seen: return True` |
| Remember visited nodes in a `list` | O(n²) | O(n) | `in` on a list is a scan; times out on the 50,000-node tests |
| Fast and slow pointers (this one) | O(n) | O(1) | Meets the O(1) memory follow-up |

Nodes can go in a set because objects are hashable by identity by default; the set then answers
"this exact node", not "a node with this value".

## Common mistakes

- Comparing values (`slow.val == fast.val`) or storing values in the set. Different nodes can
  hold equal values: `1 -> 1 -> 1 -> 1` has no cycle.
- Checking `slow is fast` *before* moving. Both start at `head`, so that reports a cycle for
  every non-empty list.
- Loop condition `while fast.next:` or `while fast:` alone. The first crashes on an empty list,
  the second crashes when `fast.next` is `None` and you read `fast.next.next`.
- Moving both pointers at the same speed. They then never meet unless they started together.

## Pattern takeaway

**Two pointers at different speeds reveal the shape of a list without extra memory.** The same
loop finds the middle of a list (when `fast` reaches the end, `slow` is halfway), which is the
first step of Reorder List.
