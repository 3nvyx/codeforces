# Hints: 49. Climbing Stairs

Open one at a time (click in Markdown preview, or `./lc hint 49`).

<details>
<summary>Hint 1</summary>

Do not try to list the sequences. Think about the **last move** of any sequence that reaches
step `n`. It was either a 1-step or a 2-step. Where were you standing just before it?

</details>

<details>
<summary>Hint 2</summary>

Every way to reach step `n` is a way to reach step `n - 1` followed by a 1-step, or a way to
reach step `n - 2` followed by a 2-step. So `ways(n) = ways(n - 1) + ways(n - 2)`. Computing that
with plain recursion repeats the same subproblems billions of times; store each answer once
(dynamic programming).

</details>

<details>
<summary>Hint 3</summary>

Build from the bottom: `ways(1) = 1`, `ways(2) = 2`, then each next value is the sum of the two
before it. You only ever need the last two values, so two variables updated in a loop of about
`n` iterations are enough. Return the last one.

</details>
