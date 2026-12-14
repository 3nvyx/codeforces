# Explanation: 41. Word Search

## Intuition

There is no clever shortcut here: you try paths. Start at a cell holding the first letter, move
to a neighbour holding the second letter, and so on. When a path gets stuck, go back one step
and try another neighbour. This "try, and undo if it fails" search is backtracking.

Two rules keep it correct:

- a path may not reuse a cell, so the cells of the **current** path must be blocked;
- when the search steps back from a cell, that cell must be unblocked again, because it is no
  longer on the current path and another path may go through it.

The search is fast enough because most paths die after one or two letters: the next letter
simply is not among the neighbours.

## Approach

`search(r, c, i)` answers "can `word[i:]` be traced starting on cell `(r, c)`?"

1. If `board[r][c] != word[i]`, return `False`. (A marked cell holds `"#"`, which never equals
   a letter, so this one test also rejects used cells.)
2. If `i` is the last index, return `True`.
3. Mark the cell: `board[r][c] = "#"`.
4. For each of the four neighbours that is on the board, call `search(neighbour, i + 1)`;
   remember if one of them returns `True` (and stop trying the others).
5. Restore the cell: `board[r][c] = word[i]`.
6. Return what step 4 found.

The answer is `True` if `search(r, c, 0)` is `True` for any cell `(r, c)`.

## Walkthrough

Board from the README, `word = "ABCB"`:

| Step | Cell | Matches | What happens |
|------|------|---------|--------------|
| 1 | (0,0) `A` | `word[0]` | mark it; neighbours: `B` (0,1), `S` (1,0) |
| 2 | (0,1) `B` | `word[1]` | mark it; neighbours: `C` (0,2), `F` (1,1), and the marked (0,0) |
| 3 | (0,2) `C` | `word[2]` | mark it; neighbours: `E` (0,3), `C` (1,2), and the marked (0,1) |
| 4 | – | `word[3] = B` | no neighbour holds `B` (the only `B` nearby is marked) → fail |
| 5 | back out | | unmark (0,2), then (0,1), then (0,0); no other start cell works → `False` |

## Complexity

Let `R × C` be the board size and `L` the length of the word.

- **Time:** O(R · C · 4 · 3^(L-1)) in the worst case: every cell as a start, 4 directions for
  the first move, at most 3 for each later move (never straight back).
- **Space:** O(L) for the recursion; marking in place needs no extra memory.

## Other approaches

| Approach | Note |
|----------|------|
| DFS with in-place marking (this one) | Standard |
| DFS with a `visited` set that you add to and remove from | Same idea; does not modify the board |
| Passing a *copy* of the visited set into each call | Correct without any "undo" step, but copying costs time and memory |
| Quick rejections before searching: the word is longer than the board has cells, or needs more copies of a letter than the board has | Cheap, and skips hopeless searches |

## Common mistakes

- Not unmarking on the way back. A cell used by a failed attempt then stays blocked for every
  later attempt, and words that are present are reported missing.
- Returning `True` straight from inside the loop over neighbours without restoring the cell.
  The board stays damaged (harmless for a single call here, but a bug in general, and fatal in
  problem 38).
- No "used" check at all, so the path walks back and forth over the same two cells.
- Checking the bounds *after* reading `board[r][c]`. A negative index does not raise an error
  in Python; it silently wraps to the other side of the board.
- Starting only from the top-left cell.

## Pattern takeaway

**Grid backtracking: mark, explore the four neighbours, unmark.** The mark/unmark pair around
the recursive calls is the whole trick, and it is the same "choose, explore, un-choose" as in
Combination Sum. Word Search II (problem 38) adds a trie to search for many words at once.
