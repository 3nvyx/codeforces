# Hints: 05. Top K Frequent Elements

Open one at a time (click in Markdown preview, or `./lc hint 5`).

<details>
<summary>Hint 1</summary>

Split it into two steps. Step one is easy: how often does each value occur? Step two is the real
question: given those frequencies, how do you pick the k largest?

</details>

<details>
<summary>Hint 2</summary>

Sorting the (value, frequency) pairs works in O(n log n), and a heap of size k gets O(n log k).
To reach O(n), notice that a frequency is an integer between 1 and `len(nums)`. A bounded integer
range is exactly what bucket sort needs.

</details>

<details>
<summary>Hint 3</summary>

Count with a dictionary. Make a list of `len(nums) + 1` empty buckets, where bucket `f` collects
the values that occur exactly `f` times. Then walk the buckets from the highest index down,
collecting values until you have `k` of them.

</details>
