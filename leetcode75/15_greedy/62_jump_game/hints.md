# Hints: 62. Jump Game

Open one at a time (click in Markdown preview, or `./lc hint 62`).

<details>
<summary>Hint 1</summary>

You do not need the actual route, only whether one exists. Notice that if you can reach index
`k`, you can also reach every index before `k` (just make a shorter last jump). So the reachable
indices always form one unbroken block starting at 0. How much information describes that block?

</details>

<details>
<summary>Hint 2</summary>

Greedy with one number: the farthest index reachable so far. Sweep left to right; each index you
can stand on may push that number further. Trying every jump from every index (backtracking or
an O(n²) DP) is far too slow for 100,000 elements.

</details>

<details>
<summary>Hint 3</summary>

Start with `farthest = 0`. For each index `i` in order: if `i > farthest`, you can never stand
on `i`, so return `False`. Otherwise update `farthest` to the larger of itself and
`i + nums[i]`. If the loop finishes, every index (including the last) was reachable: return
`True`.

</details>
