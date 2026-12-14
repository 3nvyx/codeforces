# Hints: 39. Find Median from Data Stream

Open one at a time (click in Markdown preview, or `./lc hint 39`).

<details>
<summary>Hint 1</summary>

To report the median you never need the full sorted order. You only need the one or two values
in the middle. Picture the numbers split into a smaller half and a larger half: which single
value of each half matters?

</details>

<details>
<summary>Hint 2</summary>

Keep two heaps: a max-heap holding the smaller half and a min-heap holding the larger half,
with sizes that differ by at most one. The median is then at the tops. Python's `heapq` only
provides a min-heap; store the numbers of the smaller half negated to make it behave as a
max-heap.

</details>

<details>
<summary>Hint 3</summary>

`addNum`: push the number onto the small half, then move the largest of the small half over to
the large half (this guarantees every "small" value is ≤ every "large" value). If the large
half now has more elements, move its smallest back. `findMedian`: if the small half has one
more element, its top is the median; otherwise it is the average of the two tops.

</details>
