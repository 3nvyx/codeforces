# Explanation: 15. Minimum Window Substring

## Intuition

For each right end, the best window is the one whose left end is as far right as possible while
still covering `t`. As the right end advances, that best left end never moves back (a window
that did not cover `t` before cannot be needed again). Two edges that only move forward means a
sliding window, here in its "shortest valid window" form: **grow until valid, then shrink while
still valid**.

The remaining question is how to know "the window covers `t`" in O(1) instead of comparing 52
counters every step. Keep a balance per character and a single total:

- `need[c]`: how many more copies of `c` the window still has to gain. Starts as the count of
  `c` in `t`. Goes negative when the window holds more `c` than required (a surplus).
- `missing`: how many required characters are still absent, duplicates included. Starts at
  `len(t)`. The window covers `t` exactly when `missing == 0`.

## Approach

1. `need = Counter(t)`, `missing = len(t)`, `left = 0`, no best window yet.
2. For each `right`, with `c = s[right]`:
   - if `need[c] > 0`, this `c` was actually required: `missing -= 1`;
   - `need[c] -= 1` in every case.
3. While `missing == 0`:
   - the window `s[left..right]` covers `t`; remember it if it is shorter than the best so far;
   - release `s[left]`: `need[s[left]] += 1`; if that makes it positive, the window just lost a
     required character, so `missing += 1`;
   - `left += 1`.
4. Return the best window, or `""` if `missing` never reached 0.

Why `missing` is right: a character entering the window reduces `missing` only when
`need[c] > 0`, that is, only while the window has fewer `c` than `t` demands. Surplus copies
push `need[c]` below zero without touching `missing`. On the way out the bookkeeping is undone
in reverse: only when `need[c]` climbs back above zero has a required copy really been lost.

Why the shortest window is found: for every `right`, the inner loop shrinks until the window
would stop covering `t`, so the last window recorded for that `right` is the shortest one ending
there. The global shortest ends somewhere, so it is recorded.

## Walkthrough

`s = "ADOBECODEBANC"`, `t = "ABC"`. Only the steps where the window covers `t` are shown.

| right | window when `missing` hits 0 | shrinking | best so far |
|-------|------------------------------|-----------|-------------|
| 5 (`C`) | `ADOBEC` (0..5), length 6 | record; dropping `A` makes it invalid → `left = 1` | `ADOBEC` |
| 10 (`A`) | `DOBECODEBA` (1..10), length 10 | drop `D`, `O`, `B` (a spare `B` remains at index 9), `E`: `CODEBA` (5..10) has length 6, not shorter; dropping `C` makes it invalid → `left = 6` | `ADOBEC` |
| 12 (`C`) | `ODEBANC` (6..12), length 7 | drop `O`, `D` → `EBANC` (length 5, record); drop `E` → `BANC` (length 4, record); dropping `B` makes it invalid | `BANC` |

Answer: `"BANC"`.

## Complexity

- **Time:** O(len(s) + len(t)). Building `need` reads `t` once. Each character of `s` enters the
  window once and leaves at most once, with O(1) work each time.
- **Space:** O(alphabet): one counter entry per distinct character (at most 52 letters, plus
  the answer itself).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Check every substring | O(n² · m) or worse | O(alphabet) | Only for tiny inputs |
| From every start, extend until `t` is covered | O(n²) | O(alphabet) | Times out when windows are long |
| Sliding window, compare all counters each step | O(52 · n) | O(alphabet) | Correct and fast enough; the `missing` counter just removes the factor 52 |
| Sliding window with `window` / `have` / `need` (NeetCode's version) | O(n + m) | O(alphabet) | Same idea: `have` counts *distinct* characters whose quota is met |
| Sliding window with `need` balance and `missing` (this one) | O(n + m) | O(alphabet) | |

## Common mistakes

- Treating `t` as a set. `t = "aa"` needs two `a`s; `s = "a"` must give `""`.
- Recording the window only when it first becomes valid, without shrinking. The first valid
  window is usually far from the shortest (`ADOBEC` vs `BANC`).
- Shrinking with `if` instead of `while`: several characters on the left may be removable.
- Recomputing coverage from scratch at each step (`Counter(window)` or scanning `t`), which
  brings the cost back to O(n · m) and times out on the large tests.
- Storing the best window as a slice at every improvement. Slicing copies; store
  `(start, length)` and slice once at the end.
- Returning the first window when no valid window exists. Track "no window found" explicitly
  and return `""`.

## Pattern takeaway

**Shortest window that satisfies a requirement → grow until valid, then shrink while valid,
recording as you shrink.** And when validity depends on many counters, keep one summary number
(`missing`) that changes by ±1 as elements enter and leave, so the validity test is O(1).
