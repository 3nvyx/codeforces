# 19. Reverse Linked List

**LeetCode 206** · Easy · Linked List

## Problem

You are given `head`, the first node of a singly linked list (or `None` for an empty list).
Reverse the list and return the head of the reversed list.

Each node has a value `val` and a reference `next` to the following node; the last node's
`next` is `None`. Reversing means the last node becomes the first, and every link points the
other way. Returning `None` is correct for an empty list.

## Examples

```
Input:  head = 1 -> 2 -> 3 -> 4 -> 5
Output: 5 -> 4 -> 3 -> 2 -> 1
```

```
Input:  head = 1 -> 2
Output: 2 -> 1
```

```
Input:  head = None       (empty list)
Output: None
```

## Constraints

- the list has between `0` and `5000` nodes on LeetCode; the longest test here has 1,500, so a
  recursive solution also fits inside Python's recursion limit
- `-5000 <= node.val <= 5000`

## Your task

Fill in `Solution.reverseList` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 19
```

Stuck? Go in this order: `./lc hint 19` → `explanation.md` → `reference.py`.
