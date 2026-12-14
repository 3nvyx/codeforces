# 06 · Linked List

## The pattern

A linked list is a chain of nodes; each node knows its value and the next node, nothing else.
There is no indexing and no going backwards, so every technique here is about **carrying the
right pointers with you** as you walk the chain, and about **rewiring `next` links in the right
order** so that you never lose the rest of the list.

In this kit the node class comes from `lckit` and is the same as LeetCode's:

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
```

A list is passed around as its first node (the *head*); the empty list is `None`.

## Reach for it when

- the input is a `ListNode` (obviously), and the task is to reverse, merge, split, reorder or
  remove nodes
- you need the middle, or the k-th node from the end, in one pass → two pointers at different
  speeds or a fixed distance apart
- the head itself might change or be removed → dummy node in front
- you must detect a loop without extra memory → fast and slow pointers

## Templates

```python
# 1. Walk the list
node = head
while node:
    ...
    node = node.next

# 2. Dummy head: build or edit a list without special-casing the first node
dummy = tail = ListNode()
while ...:
    tail.next = some_node
    tail = tail.next
return dummy.next

# 3. Reverse in place
prev = None
while head:
    nxt = head.next        # save the rest first
    head.next = prev       # flip the link
    prev = head
    head = nxt
return prev                # new head

# 4. Fast and slow pointers: middle of the list / cycle detection
slow = fast = head
while fast and fast.next:
    slow = slow.next
    fast = fast.next.next
    if slow is fast:       # only for cycle detection
        ...
# no cycle: slow is now the middle (the second middle if the length is even)

# 5. Two pointers n apart: when the front one hits the end, the back one is n from the end
fast = slow = dummy
for _ in range(n):
    fast = fast.next
while fast.next:
    fast = fast.next
    slow = slow.next
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 19 | Reverse Linked List | 206 | Easy | flip each `next` link, carrying `prev` |
| 20 | Merge Two Sorted Lists | 21 | Easy | dummy head, always attach the smaller front node |
| 21 | Linked List Cycle | 141 | Easy | fast pointer laps the slow one inside a cycle |
| 22 | Reorder List | 143 | Medium | find middle, reverse second half, weave |
| 23 | Remove Nth Node From End of List | 19 | Medium | dummy head, two pointers `n` apart |
| 24 | Merge k Sorted Lists | 23 | Hard | min-heap of the k front nodes |

## Python tools worth knowing cold

- `while node:` is the same as `while node is not None:`
- compare nodes with `is` (same object), not `==`, when you mean "the same node"
- multiple assignment evaluates the whole right side first:
  `a.next, a = b, a.next` is legal but easy to get wrong; a temporary variable is clearer
- `tail.next = list1 or list2` attaches whichever list is not `None`
- `heapq.heappush(heap, (value, tie_breaker, node))`: add an integer tie-breaker so that two
  equal values never force Python to compare `ListNode` objects (that raises `TypeError`)
- to debug, turn a list into a Python list: `lckit.list_values(head)`; build one with
  `lckit.build_list([1, 2, 3])`
