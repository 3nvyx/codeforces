# Explanation: 22. Reorder List

## Intuition

The target order is "one from the front, one from the back, one from the front, …". Taking
from the front is easy. Taking from the back of a singly linked list is not: there are no
backward links.

So make the back easy to read. Split the list in the middle and reverse the second half. Now
the nodes you need "from the back" are simply the front of the reversed half, and the job
becomes weaving two lists together.

```
1 -> 2 -> 3 -> 4 -> 5
split:    1 -> 2 -> 3        4 -> 5
reverse:  1 -> 2 -> 3        5 -> 4
weave:    1 -> 5 -> 2 -> 4 -> 3
```

## Approach

1. **Find the middle.** `slow = head`, `fast = head.next`. While `fast` and `fast.next` exist,
   move `slow` one step and `fast` two. `slow` stops on the last node of the first half (the
   first half gets the extra node when the length is odd).
2. **Split and reverse.** `second = slow.next`, then `slow.next = None` to cut the list.
   Reverse `second` with the standard loop (see problem 19).
3. **Weave.** With `first = head` and `second` = head of the reversed half, repeat until
   `second` is exhausted: save `first.next` and `second.next`; link `first -> second` and
   `second ->` the saved `first.next`; advance both to the saved nodes.

The second half is never longer than the first, so the weave ends exactly when `second` runs
out, and whatever is left of the first half (one node, for odd lengths) is already in place at
the end.

## Walkthrough

`head = 1 -> 2 -> 3 -> 4 -> 5`

**Middle**

| slow | fast | |
|------|------|-|
| 1 | 2 | start |
| 2 | 4 | |
| 3 | `None` (two steps past 4) | stop: first half ends at 3 |

**Split and reverse:** first half `1 -> 2 -> 3`, second half `4 -> 5` becomes `5 -> 4`.

**Weave**

| first | second | links made | list so far |
|-------|--------|------------|-------------|
| 1 | 5 | `1 -> 5`, `5 -> 2` | `1 -> 5 -> 2 -> 3` |
| 2 | 4 | `2 -> 4`, `4 -> 3` | `1 -> 5 -> 2 -> 4 -> 3` |
| 3 | `None` | stop | |

## Complexity

- **Time:** O(n). Three passes: find the middle, reverse half, weave.
- **Space:** O(1). Only a handful of pointers; no extra list.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Repeatedly walk to the tail and move it forward | O(n²) | O(1) | Times out at 50,000 nodes |
| Put all nodes in a Python list, relink using an index at each end | O(n) | O(n) | Easy to get right and fast enough; a fair first answer |
| Middle + reverse + weave (this one) | O(n) | O(1) | What the problem is designed to teach |

## Common mistakes

- Not cutting the list (`slow.next = None`). The last node of the first half still points into
  the reversed half and the result contains a cycle.
- Looping the weave on `first` instead of `second`. The second half is the shorter one; once it
  runs out, reading `second.next` raises `AttributeError` on `None`.
- Rewiring before saving: `first.next = second` destroys the only reference to the rest of the
  first half unless it was saved first.
- Swapping values, or returning a new list. The tests look at the original `head`; build the
  result by relinking the nodes you were given.
- Recursion ("attach the tail, recurse on the middle"): 50,000 nodes is far deeper than
  Python's recursion limit.

## Pattern takeaway

**Hard linked list problems are usually three easy ones in a row.** Find the middle (fast and
slow), reverse (problem 19), merge (problem 20). When you need to read a singly linked list
backwards, reverse that part first.
