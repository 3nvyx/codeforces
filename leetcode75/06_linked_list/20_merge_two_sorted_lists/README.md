# 20. Merge Two Sorted Lists

**LeetCode 21** · Easy · Linked List

## Problem

You are given the heads of two singly linked lists, `list1` and `list2`. Each list is sorted in
non-decreasing order (equal neighbours are allowed), and either may be empty (`None`).

Merge them into one sorted linked list and return its head. The merged list must contain every
node of both lists, so equal values appear as many times as they occur in total. Build it by
relinking the existing nodes; you do not need to create new ones. If both lists are empty,
return `None`.

## Examples

```
Input:  list1 = 1 -> 2 -> 4,  list2 = 1 -> 3 -> 4
Output: 1 -> 1 -> 2 -> 3 -> 4 -> 4
```

```
Input:  list1 = None,  list2 = None
Output: None
```

```
Input:  list1 = None,  list2 = 0
Output: 0
```

## Constraints

- each list has between `0` and `50` nodes
- `-100 <= node.val <= 100`
- both lists are sorted in non-decreasing order

## Your task

Fill in `Solution.mergeTwoLists` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 20
```

Stuck? Go in this order: `./lc hint 20` → `explanation.md` → `reference.py`.
