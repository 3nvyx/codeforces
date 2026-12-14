# Hints: 03. Two Sum

Open one at a time (click in Markdown preview, or `./lc hint 3`).

<details>
<summary>Hint 1</summary>

Trying every pair is O(n²). Flip the question: standing at a number `x`, you know *exactly* which
value you need to finish the pair. What is it?

</details>

<details>
<summary>Hint 2</summary>

You need `target - x`. Checking whether you have already seen that value is a lookup problem, and
a dictionary does lookups in O(1). Since the answer is a pair of *indices*, store value → index.

</details>

<details>
<summary>Hint 3</summary>

Walk the list once with the index. For each `x`: if `target - x` is already a key in the
dictionary, return its stored index together with the current one. Otherwise record `x` with its
index and move on. Check first, store second, so an element is never paired with itself.

</details>
