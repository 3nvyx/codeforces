# Explanation: 12. Best Time to Buy and Sell Stock

## Intuition

Fix the day you sell. The best you can do is to have bought at the lowest price on any earlier
day. So while scanning left to right you only need one fact about the past: the lowest price so
far. Every day becomes a candidate selling day, checked in O(1).

Seen as a sliding window: `left` is the buy day, `right` is the sell day. `right` moves forward
every step; `left` jumps to `right` whenever a new lowest price appears, because from then on
that cheaper day beats the old buy day for every future sale.

## Approach

1. `lowest = prices[0]`, `best = 0`.
2. For each `price` in order:
   - if `price < lowest`, set `lowest = price` (a better day to buy);
   - otherwise `price - lowest` is the best profit when selling today; raise `best` if needed.
3. Return `best`.

Why it is correct: the optimal trade sells on some day `j` and buys on the cheapest day before
`j`. When the loop reaches `j`, `lowest` holds exactly that cheapest earlier price, so the
optimal profit is computed at that step. And every profit the loop computes belongs to a real
trade (buy first, sell later), so `best` never overshoots.

## Walkthrough

`prices = [7, 1, 5, 3, 6, 4]`

| day | price | lowest before | action | best |
|-----|-------|---------------|--------|------|
| 0 | 7 | 7 | profit 0 | 0 |
| 1 | 1 | 7 | new lowest → 1 | 0 |
| 2 | 5 | 1 | profit 4 | 4 |
| 3 | 3 | 1 | profit 2 | 4 |
| 4 | 6 | 1 | profit 5 | 5 |
| 5 | 4 | 1 | profit 3 | 5 |

Answer: 5.

## Complexity

- **Time:** O(n). One pass, constant work per day.
- **Space:** O(1). Two variables.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Try every buy/sell pair | O(n²) | O(1) | Times out at 100,000 days |
| Running minimum (this one) | O(n) | O(1) | |
| Scan right to left with a running *maximum* of later prices | O(n) | O(1) | The mirror image; equally good |

## Common mistakes

- Returning `max(prices) - min(prices)`. The maximum may come *before* the minimum
  (`[3, 2, 6, 5, 0, 3]` gives 6 that way; the real answer is 4).
- Finding the global minimum first and then the largest price after it. In `[2, 4, 1]` the
  minimum is the last day and that approach answers 0 instead of 2.
- Returning a negative number when prices only fall. Not trading is allowed: the answer is 0.
- Resetting `best` when a new lowest price appears. The profit already found stays valid.

## Pattern takeaway

**"Best pair (i, j) with i before j" → scan j, and carry the best i seen so far in a variable.**
You do not need the whole history, only its summary. This is the simplest sliding window: the
left edge is "the best starting point so far".
