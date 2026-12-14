# Hints: 55. Coin Change

Open one at a time (click in Markdown preview, or `./lc hint 55`).

<details>
<summary>Hint 1</summary>

Taking the largest coin first fails: with coins `[1, 3, 4]` and amount 6 it gives `4 + 1 + 1`,
but `3 + 3` is better. You have to consider every coin as a candidate. Think about the **last
coin** of an optimal solution: if it has value `c`, what must be true about the coins before it?

</details>

<details>
<summary>Hint 2</summary>

If the last coin is `c`, the other coins form an optimal solution for `amount - c`. So define
`fewest(a)` = fewest coins that make exactly `a`. Then
`fewest(a) = 1 + min(fewest(a - c))` over all coins `c <= a`. There are only `amount + 1`
different subproblems: store them in a list (dynamic programming) instead of recomputing them.

</details>

<details>
<summary>Hint 3</summary>

Create a list `fewest` of length `amount + 1`, filled with a value that means "impossible" (for
example `amount + 1`, which no real answer can reach), and set `fewest[0] = 0`. For each `a`
from 1 to `amount`, and for each coin `c <= a`, set
`fewest[a] = min(fewest[a], fewest[a - c] + 1)`. At the end return `fewest[amount]`, or `-1` if
it still holds the "impossible" value.

</details>
