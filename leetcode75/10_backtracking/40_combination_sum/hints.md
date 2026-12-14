# Hints: 40. Combination Sum

Open one at a time (click in Markdown preview, or `./lc hint 40`).

<details>
<summary>Hint 1</summary>

Build a combination one number at a time and keep track of how much of the target is left.
Each choice leads to a smaller version of the same problem, which gives a tree of decisions.
The catch: how do you make sure the tree contains `[2, 2, 3]` but not also `[2, 3, 2]` and
`[3, 2, 2]`?

</details>

<details>
<summary>Hint 2</summary>

Backtracking with a **start index**. Decide that numbers are always picked in the order of the
candidate list: after picking the candidate at position `i`, the next pick may only come from
position `i` or later. Staying at `i` allows using the same number again; never going back to
an earlier position rules out the reordered duplicates.

</details>

<details>
<summary>Hint 3</summary>

`backtrack(start, remaining)` with a shared list `path`. If `remaining` is 0, save a **copy**
of `path` and return. Otherwise, for each index `i` from `start` on: skip candidates larger
than `remaining`; append the candidate, call `backtrack(i, remaining - candidate)`, then remove
it again. Sorting the candidates first lets you stop the loop at the first one that is too
large.

</details>
