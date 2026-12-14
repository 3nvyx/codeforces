# Hints: 12. Best Time to Buy and Sell Stock

Open one at a time (click in Markdown preview, or `./lc hint 12`).

<details>
<summary>Hint 1</summary>

Trying every (buy day, sell day) pair is O(n²). Turn the question around: suppose you have
already decided to *sell* on day `i`. Which earlier day would you want to have bought on? Do
you need to look back through all of them to know?

</details>

<details>
<summary>Hint 2</summary>

For a fixed selling day the best buying day is simply the cheapest day before it. That is a
running minimum, which you can carry along in one variable while scanning left to right.

</details>

<details>
<summary>Hint 3</summary>

Keep `lowest` (cheapest price seen so far) and `best` (best profit so far, starting at 0). For
each price in order: if it is lower than `lowest`, it becomes the new `lowest`; otherwise
`price - lowest` is the profit from selling today, so update `best` if it is larger. Return
`best` at the end.

</details>
