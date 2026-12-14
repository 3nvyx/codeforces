# 23. Remove Nth Node From End of List

**LeetCode 19** · Medium · Linked List

## Problem

You are given `head`, the first node of a singly linked list, and an integer `n`. Remove the
`n`-th node counting from the **end** of the list and return the head of the resulting list.

Counting starts at 1: `n = 1` is the last node, `n = 2` the one before it, and `n` equal to the
length of the list is the first node. `n` is always valid. If the removed node was the only
node, the result is the empty list: return `None`. If it was the first node, the returned head
is the old second node.

Follow-up worth aiming for: do it in a single pass over the list.

## Examples

```
Input:  head = 1 -> 2 -> 3 -> 4 -> 5, n = 2
Output: 1 -> 2 -> 3 -> 5      # 4 is the 2nd node from the end
```

```
Input:  head = 1, n = 1
Output: None                  # the list becomes empty
```

```
Input:  head = 1 -> 2, n = 2
Output: 2                     # the head itself is removed
```

## Constraints

- the list has `sz` nodes, `1 <= sz <= 30`
- `0 <= node.val <= 100`
- `1 <= n <= sz`

## Your task

Fill in `Solution.removeNthFromEnd` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 23
```

Stuck? Go in this order: `./lc hint 23` → `explanation.md` → `reference.py`.
