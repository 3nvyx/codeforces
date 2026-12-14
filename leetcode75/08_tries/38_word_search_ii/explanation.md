# Explanation: 38. Word Search II

## Intuition

Searching for each word separately costs (number of words) × (one board search). The waste is
in the shared beginnings: with 1,000 words that start with "aaaa", the per-word approach walks
every "aaaa" path on the board 1,000 times.

Turn the problem around. Instead of asking "where on the board is this word?", walk the board
once and ask at every step "is what I have spelled so far the beginning of **any** word?". A
trie answers that in O(1) per step: the current trie node *is* the set of all words that begin
with the letters walked so far. If the node has no child for the next cell's letter, no word
can continue there and the path is abandoned.

So the search explores each useful board path once, for all words together, and never explores
a path that is not a prefix of some word.

## Approach

1. **Build the trie** from nested dictionaries. At the node where a word ends, store the word
   itself under a special key (`"$"`), so it can be reported without rebuilding it.
2. **`explore(r, c, parent)`**, called only when `board[r][c]` is a key of `parent`:
   - `node = parent[letter]`;
   - if `node` holds a word, append it to the result and remove it from the node (this is what
     prevents duplicates);
   - mark the cell (overwrite it with `"#"`), call `explore` for each in-bounds neighbour whose
     letter is a key of `node`, then restore the cell;
   - if `node` is now empty, delete it from `parent` (pruning: this branch has nothing left to
     find, so later paths will not enter it).
3. Call `explore` from every cell whose letter is a key of the root. Return the result.

## Walkthrough

`board = [["o","a"],["e","t"]]`, `words = ["oat", "oa", "eta", "ox"]`

Trie: `o → a ($oa) → t ($oat)`, `o → x ($ox)`, `e → t → a ($eta)`.

| Start cell | Path explored | Trie position | Event |
|------------|---------------|---------------|-------|
| o (0,0) | o | `o` | neighbours: a (0,1) is a child, e (1,0) is not |
| | o → a | `oa` | word **"oa"** found and removed; keep going |
| | o → a → t | `oat` | word **"oat"** found; node now empty → pruned |
| a (0,1) | – | – | the root has no child `a`: skipped |
| e (1,0) | e → t → a | `eta` | word **"eta"** found |
| t (1,1) | – | – | the root has no child `t`: skipped |

Result: `["oa", "oat", "eta"]`. "ox" is never found: no path spells it.

## Complexity

Let `L` be the longest word (at most 10) and `R × C` the board size.

- **Time:** O(total letters in `words`) to build the trie, plus at most O(R · C · 4 · 3^(L-1))
  for the search: from each cell, 4 directions for the first move and at most 3 for each later
  move (never straight back). In practice the trie cuts almost all of these paths off early.
- **Space:** O(total letters in `words`) for the trie, O(L) for the recursion.

## Other approaches

| Approach | Note |
|----------|------|
| Word Search (problem 41) once per word | Correct, but repeats the shared work for every word: too slow here |
| One DFS guided by a `set` of every prefix of every word | Same pruning power as the trie; slower per step because it builds a new string at each cell |
| Trie without removing found words or pruning | Correct if the result is collected in a set; can be much slower when the board is full of repeated letters |

## Common mistakes

- Reporting a word once per path that spells it. Remove the word from the trie when it is found
  (or collect results in a set).
- Stopping the walk when a word is found. With "oa" and "oat" both in the list, the walk must
  continue past "oa".
- Forgetting to restore the cell after exploring from it, which blocks later paths.
- Marking a cell *before* looking up its letter in the trie, and then looking up the marker.
- Building one trie per starting cell, or re-inserting words: the trie is built once.

## Pattern takeaway

**Many patterns against one text or grid: index the patterns (trie), then scan the data once.**
Whenever you catch yourself looping "for each word: search everything", ask whether the words
can be merged into one structure that the search consults as it goes.
