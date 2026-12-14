# Hints: 48. Alien Dictionary

Open one at a time (click in Markdown preview, or `./lc hint 48`).

<details>
<summary>Hint 1</summary>

What does one pair of neighbouring words tell you? Compare `"wrt"` and `"wrf"` by hand: the
words agree until the third letter, so the only fact you learn is "t comes before f". Each
adjacent pair gives at most **one** such fact, from the first position where the two words
differ. Letters after that position tell you nothing. Also decide what a pair like
`"abc"`, `"ab"` means.

</details>

<details>
<summary>Hint 2</summary>

Treat every letter as a node and every fact "x comes before y" as a directed edge `x → y`. A
valid alphabet is an ordering of the nodes in which all edges point forward: a **topological
sort**. If the edges contain a cycle, no order exists. Do not forget the letters that have no
edges at all; they are still nodes.

</details>

<details>
<summary>Hint 3</summary>

Create an empty adjacency set and an in-degree of 0 for every letter that appears anywhere. For
each adjacent pair of words, walk both in parallel to the first differing position and add the
edge (only if it is new, so the in-degree is not counted twice), then stop looking at that pair.
If there is no differing position and the first word is longer, return `""`. Finally run Kahn's
algorithm: start with all letters of in-degree 0, pop one, append it to the answer, decrease the
in-degree of the letters after it. If the answer ends up shorter than the number of letters,
return `""`.

</details>
