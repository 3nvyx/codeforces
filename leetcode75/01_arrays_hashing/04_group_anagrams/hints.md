# Hints: 04. Group Anagrams

Open one at a time (click in Markdown preview, or `./lc hint 4`).

<details>
<summary>Hint 1</summary>

Comparing every string with every other string is too slow. Instead, could you compute something
*from one string alone* that comes out identical for all of its anagrams and different for
everything else?

</details>

<details>
<summary>Hint 2</summary>

Two classic "signatures": the string with its letters sorted (`"tea"` → `"aet"`), or its 26 letter
counts. Use the signature as a dictionary key and collect the strings that share it.

</details>

<details>
<summary>Hint 3</summary>

Create a dictionary from signature to list of strings (`collections.defaultdict(list)` is handy).
For each word, compute its signature and append the word to that list. Return the dictionary's
values. A dictionary key must be hashable: use a `str` or a `tuple`, not a `list`.

</details>
