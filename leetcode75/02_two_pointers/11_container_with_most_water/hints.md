# Hints: 11. Container With Most Water

Open one at a time (click in Markdown preview, or `./lc hint 11`).

<details>
<summary>Hint 1</summary>

Checking every pair of lines is O(n²): about 5 billion pairs for 100,000 lines. Start instead
from the widest possible container, the first and last line. Any other container is narrower,
so it can only win by having a taller *shorter side*. Which of the two lines is holding the
current container back?

</details>

<details>
<summary>Hint 2</summary>

Two pointers, one at each end, moving inward. The water level is set by the shorter of the two
lines. If you keep the shorter line and move the taller one, the width shrinks and the level
cannot rise, so the area can only get worse. That tells you which pointer to move.

</details>

<details>
<summary>Hint 3</summary>

`left = 0`, `right = n - 1`, `best = 0`. While `left < right`: compute
`(right - left) * min(height[left], height[right])` and update `best`; then move the pointer
that stands on the shorter line one step inward (on a tie, either one). When the pointers meet,
return `best`.

</details>
