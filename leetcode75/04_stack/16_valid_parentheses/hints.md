# Hints: 16. Valid Parentheses

Open one at a time (click in Markdown preview, or `./lc hint 16`).

<details>
<summary>Hint 1</summary>

Counting how many of each bracket you have seen is not enough: `([)]` has matching counts and
is still wrong. When you meet a closing bracket, exactly one earlier bracket is allowed to be
its partner. Which one?

</details>

<details>
<summary>Hint 2</summary>

A closer must match the most recently opened bracket that is still open. "Most recent first" is
last-in, first-out: use a stack (a Python list with `append` and `pop`). A dict that maps each
closer to its opener keeps the comparison simple.

</details>

<details>
<summary>Hint 3</summary>

Scan the string once. Push every opening bracket. For a closing bracket: if the stack is empty,
return `False`; otherwise pop the top and return `False` unless it is the matching opener.
After the scan the string is valid only if the stack is empty, because anything left was never
closed.

</details>
