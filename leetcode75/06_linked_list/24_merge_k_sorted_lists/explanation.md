# Explanation: 24. Merge k Sorted Lists

Below, `k` is the number of lists and `N` the total number of nodes.

## Intuition

Merging two sorted lists means repeatedly taking the smaller of two front nodes. With `k` lists
the rule is the same, "take the smallest front node", but there are `k` candidates. The only
real question is how to find the smallest of `k` changing candidates quickly.

That is what a min-heap is for. Keep the current front node of every list in a heap. Pop the
smallest, attach it to the result, and push the node that followed it in its own list. The heap
never holds more than `k` entries, so each of the `N` nodes costs O(log k).

## Approach

1. Build a heap with one entry `(node.val, i, node)` for the head of each non-empty list `i`.
2. `dummy = tail = ListNode()`.
3. While the heap is not empty:
   - pop the smallest entry `(val, i, node)`;
   - attach `node` at `tail` and move `tail` forward;
   - if `node.next` exists, push `(node.next.val, i, node.next)`.
4. Return `dummy.next`.

Why it is correct: every list is sorted, so the smallest node not yet in the result is always
the front of some list, and all current fronts are in the heap. Popping the minimum therefore
yields the globally smallest remaining node each time, and the result comes out sorted.

Why the index `i` is in the tuple: Python compares tuples element by element. If two entries
have the same value, it moves on to the next element. Without `i` that would be the `ListNode`
objects, which do not support `<`, and the program raises `TypeError`. A unique integer settles
every tie before the nodes are looked at.

## Walkthrough

`lists = [1 -> 4 -> 5,  1 -> 3 -> 4,  2 -> 6]` (heap entries shown as `value(list index)`)

| heap before pop | popped | pushed next | result so far |
|-----------------|--------|-------------|---------------|
| 1(0), 1(1), 2(2) | 1(0) | 4(0) | `1` |
| 1(1), 2(2), 4(0) | 1(1) | 3(1) | `1 -> 1` |
| 2(2), 3(1), 4(0) | 2(2) | 6(2) | `1 -> 1 -> 2` |
| 3(1), 4(0), 6(2) | 3(1) | 4(1) | `1 -> 1 -> 2 -> 3` |
| 4(0), 4(1), 6(2) | 4(0) | 5(0) | `... -> 4` |
| 4(1), 5(0), 6(2) | 4(1) | nothing (list 1 is done) | `... -> 4 -> 4` |
| 5(0), 6(2) | 5(0) | nothing | `... -> 5` |
| 6(2) | 6(2) | nothing | `1 -> 1 -> 2 -> 3 -> 4 -> 4 -> 5 -> 6` |

In row 5 the two 4s tie on value; the list index (0 before 1) decides, and no nodes are compared.

## Complexity

- **Time:** O(N log k). Each node is pushed once and popped once from a heap of at most `k`
  entries.
- **Space:** O(k) for the heap. The result reuses the input nodes.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Merge the lists into the result one at a time | O(N · k) | O(1) | The result is re-walked for every list; times out on the tests with tens of thousands of lists |
| Scan all `k` fronts for the minimum at every step | O(N · k) | O(1) | Same problem |
| Collect every value, sort, build a new list | O(N log N) | O(N) | Passes, but ignores that the inputs are sorted and builds new nodes |
| Divide and conquer: merge lists in pairs, round after round | O(N log k) | O(1) extra | Just as good as the heap; each round halves the number of lists and touches every node once |
| Min-heap of the fronts (this one) | O(N log k) | O(k) | |

For divide and conquer, use an iterative two-list merge. A recursive merge goes one call deep
per node, and tens of thousands of nodes is beyond Python's recursion limit.

## Common mistakes

- Pushing `(node.val, node)`. It works until two values tie, then crashes with
  `TypeError: '<' not supported between instances of 'ListNode' and 'ListNode'`.
- Pushing `None` for empty lists, or reading `.val` of a `None` head. Skip empty lists when
  building the heap.
- Forgetting to push the popped node's successor, which loses the rest of that list.
- Not handling `lists == []` or all lists empty. With a dummy node these need no special code:
  the loop simply never runs and `dummy.next` is `None`.
- Merging one list at a time and calling it O(N log k). It is O(N · k): the early lists are
  walked again on every later merge.

## Pattern takeaway

**"Repeatedly take the smallest of k moving candidates" → min-heap of size k.** The same shape
appears in k-way merging of files, "k closest" problems and Dijkstra's algorithm. In Python,
always give heap tuples a unique tie-breaker before any element that cannot be compared.
