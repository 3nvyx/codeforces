# Explanation: 13. Longest Substring Without Repeating Characters

## Intuition

Keep a window `s[left..right]` that never contains a repeat. Extend it to the right one
character at a time. When the new character `c` is already in the window, the window must lose
the earlier `c`, and everything before it too, since a window is contiguous. So `left` jumps to
just past the earlier `c`.

`left` only ever moves forward. That is what makes this O(n): a start position that has been
passed can never begin a longer repeat-free substring later, because it would contain the pair
of equal characters that made us pass it.

## Approach

1. `last_seen = {}` maps each character to the index of its most recent occurrence.
   `left = 0`, `best = 0`.
2. For each index `right` with character `c`:
   - if `c` is in `last_seen` and `last_seen[c] >= left`, the earlier `c` is inside the window:
     set `left = last_seen[c] + 1`;
   - record `last_seen[c] = right`;
   - `best = max(best, right - left + 1)`.
3. Return `best`.

The window is repeat-free after every step, and for each `right` it is the *longest* repeat-free
window ending there (moving `left` any less would keep the repeat). The longest substring
overall ends at some `right`, so it is measured.

## Walkthrough

`s = "abba"`

| right | c | last_seen[c] | inside window? | left after | window | best |
|-------|---|--------------|----------------|------------|--------|------|
| 0 | a | none | no | 0 | `a`  | 1 |
| 1 | b | none | no | 0 | `ab` | 2 |
| 2 | b | 1 | yes (1 >= 0) | 2 | `b`  | 2 |
| 3 | a | 0 | no (0 < 2)   | 2 | `ba` | 2 |

The last row is the trap. The earlier `a` at index 0 is no longer in the window. Without the
`>= left` check, `left` would jump back to 1 and the window `bba` would be counted as length 3.

## Complexity

- **Time:** O(n). One pass; each step is a couple of dict operations.
- **Space:** O(min(n, alphabet size)) for the dict: at most one entry per distinct character.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Test every substring with a set | O(n³) | O(n) | Hopeless at 50,000 characters |
| From every start, extend until a repeat | O(n · alphabet) | O(alphabet) | Passes here, because a repeat-free run cannot be longer than the alphabet (95 characters) |
| Window + set, removing `s[left]` one at a time until the repeat is gone | O(n) | O(alphabet) | Same idea, `left` walks instead of jumping |
| Window + last-seen index (this one) | O(n) | O(alphabet) | |

## Common mistakes

- Leaving out `last_seen[c] >= left`, so a stale occurrence moves `left` backwards (`"abba"`,
  `"tmmzuxt"`).
- Throwing the whole window away on a repeat and restarting at the current character. In
  `"dvdf"` that loses `"vdf"` and answers 2 instead of 3.
- Window length off by one: it is `right - left + 1`.
- Updating `best` only when a repeat is found, which misses the final window (`"au"` → 2).
- Treating the input as lowercase letters only. Spaces, digits and symbols are all characters.

## Pattern takeaway

**"Longest contiguous stretch with property P" → grow right, repair by moving left, never move
left back.** Remembering *where* something was last seen lets `left` jump straight to the right
place instead of creeping.
