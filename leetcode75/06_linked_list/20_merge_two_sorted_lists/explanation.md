# Explanation: 20. Merge Two Sorted Lists

## Intuition

Because each list is sorted, its smallest remaining node is always at its front. So the
smallest node overall is one of only two candidates. Repeatedly take the smaller front node and
append it to the result. This is the merge step of merge sort, done by relinking nodes instead
of copying values.

A *dummy* node in front of the result means "append to the tail" works from the first node on,
with no `if this is the first node` branch.

## Approach

1. `dummy = tail = ListNode()`.
2. While both `list1` and `list2` are non-empty:
   - if `list1.val <= list2.val`, attach `list1`'s front node to `tail` and advance `list1`;
     otherwise do the same with `list2`;
   - advance `tail` to the node just attached.
3. One list is now empty. Attach the other one whole: `tail.next = list1 or list2`.
4. Return `dummy.next`.

Why it is correct: the node attached at each step is the smallest of everything not yet
attached (it is the smaller of the two fronts, and each front is the smallest of its list). So
the result grows in sorted order. The leftover of the longer list is already sorted and every
value in it is at least as large as the tail, so linking it in one step is safe.

## Walkthrough

`list1 = 1 -> 2 -> 4`, `list2 = 1 -> 3 -> 4`

| list1 front | list2 front | attach | result so far |
|-------------|-------------|--------|---------------|
| 1 | 1 | list1's 1 (tie → list1) | `1` |
| 2 | 1 | list2's 1 | `1 -> 1` |
| 2 | 3 | 2 | `1 -> 1 -> 2` |
| 4 | 3 | 3 | `1 -> 1 -> 2 -> 3` |
| 4 | 4 | list1's 4 | `1 -> 1 -> 2 -> 3 -> 4` |
| empty | 4 | loop ends; attach the rest of list2 | `1 -> 1 -> 2 -> 3 -> 4 -> 4` |

## Complexity

- **Time:** O(n + m). Each step attaches one node; the leftover is attached in O(1).
- **Space:** O(1). Only the dummy node is new; all other nodes are reused.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Iterative with dummy head (this one) | O(n + m) | O(1) | |
| Recursive: the smaller head's `next` becomes the merge of the rest | O(n + m) | O(n + m) call stack | Very short to write; recursion depth equals the total length |
| Collect all values, sort, build a new list | O((n + m) log(n + m)) | O(n + m) | Ignores that the inputs are already sorted |

## Common mistakes

- Forgetting to advance `tail` after attaching a node, so each attachment overwrites the last.
- Dropping the leftover: when the loop ends, one list may still have nodes
  (`[1, 3, 5, 7, 9]` merged with `[2, 4]`).
- Returning `dummy` instead of `dummy.next`: the result then starts with a bogus `0` node.
- Looping `while list1 or list2` and then reading `.val` of the list that is already `None`.
- Handling "one list is empty" with special cases up front and getting one of them wrong. With
  the dummy node and step 3 there are no special cases.

## Pattern takeaway

**Building or editing a list whose head is not known yet → dummy node + tail pointer.** And
"merge sorted sequences by repeatedly taking the smallest front" is the idea that Merge k
Sorted Lists scales up with a heap.
