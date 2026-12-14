# 09 · Heap / Priority Queue

## The pattern

A heap is a collection that always knows its smallest element. Adding an element and removing
the smallest one both cost O(log n); looking at the smallest one costs O(1). It does **not**
keep the rest in sorted order, and that is why it is cheaper than sorting again and again.

Python's `heapq` works on a plain list and is a **min-heap**. For a max-heap, store negated
numbers.

## Reach for it when

- you repeatedly need the smallest or largest item of a collection that keeps changing
- you need the k largest / k smallest / k most frequent items (keep a heap of size k)
- you are merging several sorted sequences
- you need a running median or another "middle" statistic (two heaps)
- you are always processing "the cheapest next thing" (scheduling, Dijkstra's algorithm)

## Templates

```python
import heapq

# 1. Basics (min-heap on a list)
heap = []
heapq.heappush(heap, 5)
smallest = heap[0]                 # look, O(1)
smallest = heapq.heappop(heap)     # remove, O(log n)
heapq.heapify(nums)                # turn an existing list into a heap in O(n)

# 2. Max-heap by negation
heapq.heappush(heap, -x)
largest = -heap[0]
largest = -heapq.heappop(heap)

# 3. Keep the k largest values seen so far (min-heap of size k)
heap = []
for x in nums:
    heapq.heappush(heap, x)
    if len(heap) > k:
        heapq.heappop(heap)        # drop the smallest of the k + 1
# heap[0] is now the k-th largest

# 4. Two heaps around the median
small, large = [], []              # small: max-heap (negated), large: min-heap
def add(num):
    heapq.heappush(small, -num)
    heapq.heappush(large, -heapq.heappop(small))    # keep small <= large
    if len(large) > len(small):                     # keep len(small) >= len(large)
        heapq.heappush(small, -heapq.heappop(large))
def median():
    if len(small) > len(large):
        return float(-small[0])
    return (-small[0] + large[0]) / 2

# 5. Heap entries with a priority: tuples compare by their first item
heapq.heappush(heap, (priority, item))
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 39 | Find Median from Data Stream | 295 | Hard | max-heap for the smaller half, min-heap for the larger half |

Also solved with a heap elsewhere in the kit: Top K Frequent Elements (problem 05) and Merge K
Sorted Lists (problem 24).

## Python tools worth knowing cold

- `heapq.heappush`, `heapq.heappop`, `heapq.heapify`, `heap[0]`
- `heapq.heappushpop(heap, x)` (push, then pop the smallest) and `heapq.heapreplace(heap, x)`
  (pop the smallest, then push): one step instead of two
- `heapq.nlargest(k, items)` / `heapq.nsmallest(k, items)` for one-off top-k questions
- tuples `(priority, tie_breaker, item)` when items themselves cannot be compared
- `/` is true division and returns a float; `//` rounds down (also for negative numbers)
