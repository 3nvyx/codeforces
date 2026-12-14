# Explanation: 48. Alien Dictionary

## Intuition

The sorted list is evidence about the alphabet. The job has two halves:

1. **Extract the facts.** Sorting compares words at the first position where they differ. So for
   two neighbouring words, the letters at that position are in alphabet order: an edge
   `first_letter → second_letter`. Nothing else can be concluded from that pair. Comparing only
   *adjacent* words is enough: any rule you could get from two words further apart is already
   implied by the chain of neighbours between them.
2. **Combine the facts.** "Order these items so that every `x → y` has x first" is a topological
   sort. A cycle in the edges means the evidence contradicts itself.

One special case produces no edge but still matters: if two neighbours never differ and the first
one is longer (`"abc"` before `"ab"`), the list is not sorted under any alphabet.

## Approach

1. Make a node for **every** letter in any word: `comes_after[ch] = set()`, `indegree[ch] = 0`.
2. For each adjacent pair `(first, second)`, zip them:
   - at the first `a != b`: add edge `a → b` if it is not there yet (and bump `indegree[b]`),
     then `break`;
   - if the loop finishes without a difference and `len(first) > len(second)`, return `""`.
3. Kahn's algorithm: queue all letters with in-degree 0; pop a letter, append it to `order`,
   decrement the in-degree of each letter that comes after it, enqueue those that reach 0.
4. If `order` contains every letter, join and return it. Otherwise some letters are stuck on a
   cycle: return `""`.

Python detail: the `for ... else` in the reference runs the `else` block only when the loop was
not left by `break`, which is exactly the "no difference found" case.

## Walkthrough

`words = ["wrt", "wrf", "er", "ett", "rftt"]`, letters `w r t f e`.

| Pair | First difference | Edge |
|------|------------------|------|
| `wrt`, `wrf` | position 2: `t` vs `f` | `t → f` |
| `wrf`, `er` | position 0: `w` vs `e` | `w → e` |
| `er`, `ett` | position 1: `r` vs `t` | `r → t` |
| `ett`, `rftt` | position 0: `e` vs `r` | `e → r` |

In-degrees: `w: 0, e: 1, r: 1, t: 1, f: 1`.

| Queue | Pop | order | In-degree that drops to 0 |
|-------|-----|-------|---------------------------|
| `[w]` | w | `w` | e |
| `[e]` | e | `we` | r |
| `[r]` | r | `wer` | t |
| `[t]` | t | `wert` | f |
| `[f]` | f | `wertf` | none |

All 5 letters are placed → `"wertf"`.

## Complexity

Let `C` be the total number of characters in all words and `U ≤ 26` the number of distinct
letters.

- **Time:** O(C). Building the nodes reads every character once, comparing neighbours reads at
  most the length of the shorter word per pair, and the topological sort handles at most 26
  nodes and 26² edges.
- **Space:** O(U²) for the edges, i.e. O(1) for a fixed alphabet (plus the output).

## Other approaches

**DFS topological sort.** Give each letter a state (unvisited, on the current path, finished).
DFS from every letter; when a letter finishes, append it to a list; meeting a letter that is on
the current path means a cycle → `""`. The finished list is the alphabet **reversed**, so reverse
it at the end. Same complexity; Kahn's version makes the cycle check a simple length comparison.

## Common mistakes

- Missing the prefix rule: `["abc", "ab"]` must return `""`. (`["ab", "abc"]` is fine.)
- Not stopping at the first difference. From `"ab"`, `"ba"` you learn `a → b` only; continuing to
  the second position would add the bogus rule `b → a` and report a contradiction.
- Leaving out letters that have no edges. `["abc"]` has no rules at all, yet the answer must
  contain `a`, `b` and `c`.
- Counting a repeated rule twice in the in-degree while storing it once in a set. The in-degree
  then never returns to 0 and a valid input looks cyclic.
- Comparing every pair of words instead of neighbours: harmless but unnecessary.
- Comparing letters of the *same word* with each other. The order of letters inside a word says
  nothing about the alphabet.
- Returning the DFS post-order without reversing it.

## Pattern takeaway

**Pairwise "x before y" facts + "find a consistent order" = build a graph, topologically sort,
and a cycle means impossible.** The hard part of this problem is not the sort but reading the
input carefully: which facts a sorted list really gives you, and which nodes exist even when no
fact mentions them.
