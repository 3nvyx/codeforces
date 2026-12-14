# Hints: 21. Linked List Cycle

Open one at a time (click in Markdown preview, or `./lc hint 21`).

<details>
<summary>Hint 1</summary>

Walk the list. If there is no cycle you reach `None` and you are done. If there is a cycle you
walk forever, so you need a way to notice "I have been at this exact node before". The simple
way is to remember every node you visit (the node objects themselves, not their values, since
values can repeat). Can you manage without remembering anything?

</details>

<details>
<summary>Hint 2</summary>

Use two pointers that move at different speeds: `slow` one node per step, `fast` two nodes per
step. Think of two runners on a track. On a straight road the faster one simply reaches the end
first. On a circular track the faster one eventually comes up behind the slower one and they
are at the same spot.

</details>

<details>
<summary>Hint 3</summary>

Start `slow` and `fast` at `head`. While `fast` and `fast.next` are both not `None`: move `slow`
one step and `fast` two steps; if they are now the same node (`slow is fast`), return `True`.
If the loop ends, `fast` fell off the end of the list, so there is no cycle: return `False`.

</details>
