# 22. Reorder List

**LeetCode 143** · Medium · Linked List

## Problem

You are given `head`, the first node of a singly linked list with nodes

```
L0 -> L1 -> L2 -> ... -> Ln-1 -> Ln
```

Rearrange it so that nodes are taken alternately from the front and from the back:

```
L0 -> Ln -> L1 -> Ln-1 -> L2 -> Ln-2 -> ...
```

Do this **in place**: relink the existing nodes (do not just swap their values) and return
nothing. The tests look at the list starting from the original `head` node after your function
has run; `head` stays the first node, so there is nothing to return.

With an odd number of nodes the middle node ends up last. Lists of one or two nodes are already
in the required order.

## Examples

```
Input:  head = 1 -> 2 -> 3 -> 4
After:  1 -> 4 -> 2 -> 3
```

```
Input:  head = 1 -> 2 -> 3 -> 4 -> 5
After:  1 -> 5 -> 2 -> 4 -> 3
```

```
Input:  head = 1 -> 2
After:  1 -> 2
```

## Constraints

- the list has between `1` and `50_000` nodes
- `1 <= node.val <= 1000`
- the largest tests use the full 50,000 nodes: use loops, not recursion, to stay inside
  Python's recursion limit

## Your task

Fill in `Solution.reorderList` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 22
```

Stuck? Go in this order: `./lc hint 22` → `explanation.md` → `reference.py`.
