# Hints: 63. Insert Interval

Open one at a time (click in Markdown preview, or `./lc hint 63`).

<details>
<summary>Hint 1</summary>

The list is already sorted and overlap-free, so do not sort again or compare pairs. Relative to
the new interval, every existing interval falls into one of three groups: entirely before it,
overlapping it, or entirely after it. And because of the sorting, the groups appear in exactly
that order.

</details>

<details>
<summary>Hint 2</summary>

One linear pass with three phases. "Entirely before" means its end is smaller than the new
start. "Entirely after" means its start is larger than the new end. Everything in between
overlaps (or touches) and has to be folded into the new interval by widening it.

</details>

<details>
<summary>Hint 3</summary>

Phase 1: copy intervals to the result while `interval.end < new.start`. Phase 2: while
`interval.start <= new.end`, set `new.start = min(new.start, interval.start)` and
`new.end = max(new.end, interval.end)`; when the phase ends, append the widened new interval
(append it even if phase 2 never ran). Phase 3: copy the rest unchanged.

</details>
