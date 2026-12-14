# 21. Linked List Cycle

**LeetCode 141** · Easy · Linked List

## Problem

You are given `head`, the first node of a singly linked list (or `None`). Return `True` if the
list contains a cycle, otherwise `False`.

A list has a cycle when following `next` links eventually brings you back to a node you have
already visited, so the walk never reaches `None`. This happens when the last node's `next`
points at some earlier node (or at itself) instead of `None`.

Only `head` is passed to your function. The examples describe each list with its values plus
`pos`, the index of the node the tail links back to (`-1` means no cycle); `pos` is there to
explain the input and is not given to you. Values may repeat, so two nodes with the same value
are not necessarily the same node.

Follow-up worth aiming for: use O(1) extra memory.

## Examples

```
Input:  head = 3 -> 2 -> 0 -> -4, tail links back to index 1   (pos = 1)
Output: True          # 3 -> 2 -> 0 -> -4 -> 2 -> 0 -> -4 -> ...
```

```
Input:  head = 1 -> 2, tail links back to index 0              (pos = 0)
Output: True
```

```
Input:  head = 1, tail's next is None                          (pos = -1)
Output: False
```

## Constraints

- the list has between `0` and `10_000` nodes on LeetCode; the tests here go up to 50,000
- `-100_000 <= node.val <= 100_000`
- `pos` is `-1` or a valid index into the list

## Your task

Fill in `Solution.hasCycle` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 21
```

Stuck? Go in this order: `./lc hint 21` → `explanation.md` → `reference.py`.
