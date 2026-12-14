# Hints: 50. House Robber

Open one at a time (click in Markdown preview, or `./lc hint 50`).

<details>
<summary>Hint 1</summary>

"Take every other house" is not always best: in `[2, 1, 1, 2]` the answer skips two houses in a
row. Instead of guessing a pattern, look at the **last house** only. Either you rob it or you do
not. What is the best you can do in each case, in terms of smaller versions of the same problem?

</details>

<details>
<summary>Hint 2</summary>

Let `best(i)` be the most money you can take from the first `i` houses. If you skip house `i`,
you get `best(i - 1)`. If you rob it, house `i - 1` is off limits, so you get its money plus
`best(i - 2)`. Take the larger. That recurrence, filled in from left to right, is the whole
dynamic program.

</details>

<details>
<summary>Hint 3</summary>

Keep two running values: the best total up to the previous house and the best total up to the
house before that, both starting at 0. For each house compute
`max(best_so_far, best_before_previous + money)`, then shift the two values forward. After the
last house, the newest value is the answer.

</details>
