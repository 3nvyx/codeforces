# Hints: 56. Maximum Product Subarray

Open one at a time (click in Markdown preview, or `./lc hint 56`).

<details>
<summary>Hint 1</summary>

For maximum *sum* you keep one running value: the best sum of a subarray ending at the current
element. Try the same with products on `[-2, 3, -4]`. The best product ending at `3` is `3`, yet
the answer `24` comes from `-6 * -4`. Which other piece of information about the subarrays
ending at `3` would have saved you?

</details>

<details>
<summary>Hint 2</summary>

A very negative product is one multiplication by a negative number away from being a very
positive one. So track two values for the subarrays ending at each position: the **largest**
product and the **smallest** product. Each new element updates both from the previous pair.

</details>

<details>
<summary>Hint 3</summary>

Initialise `largest`, `smallest` and `best` with the first element. For every later element
`x`: the candidates are `x` alone, `largest * x` and `smallest * x`; the new `largest` is the
max of the three and the new `smallest` the min of the three (compute both from the **old**
values). Update `best` with the new `largest`. Zeros need no special case: after a zero both
values are 0, and the next element restarts through the "`x` alone" candidate.

</details>
