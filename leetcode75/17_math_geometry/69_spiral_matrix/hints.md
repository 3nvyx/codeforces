# Hints: 69. Spiral Matrix

Open one at a time (click in Markdown preview, or `./lc hint 69`).

<details>
<summary>Hint 1</summary>

The spiral is a sequence of rings: read the outer border of the grid, and what remains is a
smaller grid with the same task. So you need a compact way to describe "the part of the grid
that has not been read yet" and to shrink it after each side.

</details>

<details>
<summary>Hint 2</summary>

Keep four boundaries: `top`, `bottom`, `left`, `right`. Reading the top row uses it up, so
`top` moves down by one; reading the right column moves `right` left by one; and so on. The
loop continues while `top <= bottom` and `left <= right`.

</details>

<details>
<summary>Hint 3</summary>

Each round: go right along row `top`, then `top += 1`; go down column `right`, then
`right -= 1`; **if `top <= bottom`** go left along row `bottom`, then `bottom -= 1`;
**if `left <= right`** go up column `left`, then `left += 1`. The two `if` checks matter when
the remaining part is a single row or a single column: without them those cells are read twice.

</details>
