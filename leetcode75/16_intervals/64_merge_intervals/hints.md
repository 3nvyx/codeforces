# Hints: 64. Merge Intervals

Open one at a time (click in Markdown preview, or `./lc hint 64`).

<details>
<summary>Hint 1</summary>

Checking every pair of intervals is O(n²) and gets messy, because one merge can create new
overlaps. What if the intervals were arranged so that everything able to overlap the current
one came immediately after it?

</details>

<details>
<summary>Hint 2</summary>

Sort by start. Then sweep once while holding a single "current block". The next interval either
starts inside the block (so it belongs to it) or starts after the block ends (so the block is
finished, and no later interval can reach back into it either).

</details>

<details>
<summary>Hint 3</summary>

Sort the intervals. Keep a result list. For each `[start, end]`: if the result is non-empty and
`start <=` the end of the last block, extend that block's end to the larger of the two ends;
otherwise append `[start, end]` as a new block. Use `<=` so touching intervals merge, and use
`max` because the new interval may sit entirely inside the block.

</details>
