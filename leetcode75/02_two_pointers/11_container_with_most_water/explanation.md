# Explanation: 11. Container With Most Water

## Intuition

Area = width × height of the shorter line. Start with the widest container (both ends) and
shrink inward. Each step gives up one unit of width, so it is only worth it if the limiting
height can go up. The limit is the shorter line, so that is the one to replace.

## Approach

1. `left = 0`, `right = n - 1`, `best = 0`.
2. While `left < right`:
   - area = `(right - left) * min(height[left], height[right])`; keep the maximum;
   - move the pointer at the shorter line one step inward (either one on a tie).
3. Return `best`.

**Why discarding the shorter line is safe.** Say `height[left] <= height[right]`. Consider every
container that uses the line `left` together with some line `j` strictly between the pointers.
Its width is smaller than `right - left`, and its water level is at most `height[left]`. So it
holds no more than the container we just measured. The line `left` has already given its best
possible result and can be dropped. (Containers pairing `left` with a line *outside* the
pointers were ruled out the same way in earlier steps.) Nothing better than `best` is ever
thrown away, so when the pointers meet, `best` is the true maximum.

## Walkthrough

`height = [1, 8, 6, 2, 5, 4, 8, 3, 7]`

| left (h) | right (h) | width | area | best | move |
|----------|-----------|-------|------|------|------|
| 0 (1) | 8 (7) | 8 | 8  | 8  | left is shorter → `left` |
| 1 (8) | 8 (7) | 7 | 49 | 49 | right is shorter → `right` |
| 1 (8) | 7 (3) | 6 | 18 | 49 | `right` |
| 1 (8) | 6 (8) | 5 | 40 | 49 | tie → `right` |
| 1 (8) | 5 (4) | 4 | 16 | 49 | `right` |
| 1 (8) | 4 (5) | 3 | 15 | 49 | `right` |
| 1 (8) | 3 (2) | 2 | 4  | 49 | `right` |
| 1 (8) | 2 (6) | 1 | 6  | 49 | `right`, pointers meet |

Answer: 49.

## Complexity

- **Time:** O(n). Each step moves one pointer inward; they meet after n − 1 steps.
- **Space:** O(1).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Check every pair | O(n²) | O(1) | Times out at 100,000 lines |
| Two pointers (this one) | O(n) | O(1) | Needs the "drop the shorter line" argument |

## Common mistakes

- Moving the *taller* pointer, or always the same pointer. The area can then never improve and
  good pairs are skipped.
- Picking the two tallest lines. Width matters as much as height: in `[1, 2, 4, 3]` the two
  tallest are adjacent and hold only 3, while lines 2 and 3 two apart hold 4.
- Using the taller line (or the sum, or the average) as the water level. It is the `min`.
- Width off by one: the distance between index `i` and `j` is `j - i`, not `j - i + 1`.
- Confusing this with Trapping Rain Water, where the lines in between *do* matter.

## Pattern takeaway

**Start with the widest pair and shrink, always giving up the side that limits you.** Two
pointers from the ends work whenever you can prove that one of the two current elements can
never be part of a better answer.
