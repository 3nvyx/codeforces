# 24. Merge k Sorted Lists

**LeetCode 23** · Hard · Linked List

## Problem

You are given `lists`, a Python list holding the heads of `k` singly linked lists. Every linked
list is sorted in non-decreasing order. Some of them may be empty (their entry is `None`), and
`lists` itself may be empty.

Merge all of them into a single sorted linked list and return its head. The result must contain
every node of every input list, so equal values appear as often as they occur in total. If there
are no nodes at all, return `None`.

## Examples

```
Input:  lists = [1 -> 4 -> 5,  1 -> 3 -> 4,  2 -> 6]
Output: 1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6
```

```
Input:  lists = []
Output: None
```

```
Input:  lists = [None]        (one list, and it is empty)
Output: None
```

## Constraints

- `k = len(lists)`, `0 <= k <= 10_000` on LeetCode; the tests here go up to 30,000 lists
- each linked list has between `0` and `500` nodes
- `-10_000 <= node.val <= 10_000`
- every linked list is sorted in non-decreasing order
- the total number of nodes is at most `10_000` on LeetCode; the tests here go up to 30,000
- with that many nodes, merge with loops: a recursive merge that deep exceeds Python's
  recursion limit

## Your task

Fill in `Solution.mergeKLists` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 24
```

Stuck? Go in this order: `./lc hint 24` → `explanation.md` → `reference.py`.
