# Hints: 09. Valid Palindrome

Open one at a time (click in Markdown preview, or `./lc hint 9`).

<details>
<summary>Hint 1</summary>

Forget the symbols for a moment. How do you check that a plain word like `"level"` is a
palindrome? You compare the first character with the last, the second with the second to last,
and so on towards the middle. The symbols only change *which* characters you compare.

</details>

<details>
<summary>Hint 2</summary>

Use two pointers, one starting at each end and both moving inward. `ch.isalnum()` tells you
whether a character counts (letter or digit), and `ch.lower()` removes the case difference.

</details>

<details>
<summary>Hint 3</summary>

While `left < right`: if the left character does not count, step `left` forward; else if the
right character does not count, step `right` back; else compare the two in lowercase. Different
means return `False`; equal means move both pointers inward. If the pointers meet without a
mismatch, return `True`.

</details>
