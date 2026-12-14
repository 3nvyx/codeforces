# Explanation: 37. Design Add and Search Words Data Structure

## Intuition

Store the words in a trie, exactly as in problem 36. A lookup walks down the trie one character
at a time. A normal letter leaves no choice: there is one child to follow, or none. A dot is a
choice point: any child will do for this position, but you do not know in advance which one
leads to a full match, so you try them one by one.

"Try, and come back if it fails" is depth-first search with backtracking. The recursion stack
remembers where you were, so after a failed attempt you automatically continue with the next
child.

The trie pays off because the letters *before* a dot narrow the search to one node, and the
letters *after* a dot immediately discard the children that do not fit.

## Approach

- **addWord(word):** the usual trie insert; set `is_word` on the final node.
- **search(word):** call `match(root, 0)` where `match(node, i)` is:
  1. `i == len(word)` → return `node.is_word` (the pattern is used up: a word must end here);
  2. `word[i] == "."` → return `any(match(child, i + 1) for child in node.children.values())`;
  3. otherwise → `child = node.children.get(word[i])`; return
     `child is not None and match(child, i + 1)`.

## Walkthrough

Stored: "bad", "dad", "mad". The root has children `b`, `d`, `m`.

`search(".ad")`:

| Position | Character | What happens |
|----------|-----------|--------------|
| 0 | `.` | try child `b` first |
| 1 | `a` | under `b` there is a child `a`: follow it |
| 2 | `d` | under `ba` there is a child `d`: follow it |
| 3 | end | the node for "bad" is marked as a word → `True` |

`any(...)` stops at the first success, so `d` and `m` are never tried.

`search("b.")`: follow `b`; the dot tries its only child `a`; the pattern ends at the node for
"ba", which is not marked → `False`.

## Complexity

With `L` the length of the word and `d` the number of dots:

- **addWord:** O(L) time.
- **search:** O(L) without dots. Each dot can multiply the number of paths by up to 26, so the
  worst case is O(26^d · L); with at most 2 dots that is still small.
- **Space:** O(total letters stored), plus O(L) recursion depth during a search.

## Other approaches

| Approach | search cost | Note |
|----------|-------------|------|
| Trie + DFS on dots (this one) | O(26^d · L) | Independent of the number of stored words when dots are few |
| Words grouped by length, compare the pattern with each word of that length | O(N · L) | Simple, but slow when many words share the length (N = number of words) |
| A set for dot-free lookups, plus scanning for patterns with dots | O(N · L) with dots | Same weakness |

## Common mistakes

- Following only the first child at a dot. If that branch fails, the others must be tried.
- Returning `True` when the pattern runs out, without checking the end-of-word flag. "ba" must
  not match "bad".
- Letting a dot match zero letters, or continuing past the end of a stored word.
- Writing the search as a single loop with one "current node". A loop cannot come back to an
  earlier choice; use recursion or keep a list of all current nodes.
- Forgetting that `"."` on an empty dictionary is `False` (the root has no children).

## Pattern takeaway

**Trie + DFS: when a character allows several continuations, branch over the children.** The
same combination handles wildcards, "words within one edit", and, with a board instead of a
pattern, Word Search II (problem 38).
