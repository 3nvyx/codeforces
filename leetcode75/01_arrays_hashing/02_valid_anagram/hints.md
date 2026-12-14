# Hints: 02. Valid Anagram

Open one at a time (click in Markdown preview, or `./lc hint 2`).

<details>
<summary>Hint 1</summary>

Order does not matter for an anagram, only *how many* of each letter there are. Is there a quick
check that rules out many inputs immediately? (Think about the lengths.)

</details>

<details>
<summary>Hint 2</summary>

Count the letters. A dictionary (or `collections.Counter`, or a list of 26 integers) mapping
letter → number of occurrences summarises a string in a way that ignores order.

</details>

<details>
<summary>Hint 3</summary>

If the lengths differ, return `False`. Otherwise count every letter of `s`, then walk `t` and
subtract one for each letter. If you ever need a letter whose count is already zero, return
`False`. If you get through all of `t`, return `True`.

</details>
