# Explanation: 36. Implement Trie (Prefix Tree)

## Intuition

Store the words letter by letter along paths of a tree. The root stands for the empty string;
following the link labelled `a`, then `p`, then `p` takes you to the node that stands for
"app". Words that begin the same way share the beginning of their path.

Two facts make the three operations easy:

- a prefix exists among the stored words **exactly when its path exists** in the tree;
- a path existing is not enough for `search`: after inserting only "apple", the path for "app"
  is there too. So each node carries a flag that is set only where an inserted word ends.

Every operation is a single walk down from the root, one step per letter. Its cost depends on
the length of the word, not on how many words are stored.

## Approach

Node: `children` (dict: letter → node) and `is_word` (bool, initially `False`).

- **insert(word):** from the root, for each letter go to `children[letter]`, creating the node
  if it is missing. Set `is_word = True` on the last node.
- **walk(text)** (shared helper): from the root, follow the letters; return `None` as soon as
  a child is missing, otherwise return the node reached.
- **search(word):** `node = walk(word)`; return `node is not None and node.is_word`.
- **startsWith(prefix):** return `walk(prefix) is not None`.

## Walkthrough

After `insert("apple")` and `insert("app")` (a `*` marks `is_word`):

```
root ─a─ ○ ─p─ ○ ─p─ ●* ─l─ ○ ─e─ ●*
```

| Call | Walk | Result |
|------|------|--------|
| `search("apple")` | a, p, p, l, e all exist; final node is marked | `True` |
| `search("appl")` | a, p, p, l exist; final node is not marked | `False` |
| `startsWith("appl")` | the path exists | `True` |
| `search("apt")` | a, p exist; no child `t` | `False` |
| `startsWith("b")` | the root has no child `b` | `False` |

## Complexity

With `L` the length of the word or prefix:

- **Time:** O(L) for each of `insert`, `search`, `startsWith`.
- **Space:** O(total number of letters inserted) in the worst case; shared beginnings are
  stored once.

## Other approaches

| Approach | insert | search | startsWith | Note |
|----------|--------|--------|------------|------|
| Trie (this one) | O(L) | O(L) | O(L) | What the problem asks for |
| List or set of words, scan for prefixes | O(1) | O(1) with a set | O(N · L) | Too slow with many words (N = number of words) |
| One set of words plus one set of all their prefixes | O(L²) | O(L) | O(L) | Works, but copies every prefix as its own string |
| Sorted list + binary search (`bisect`) | O(N) | O(L log N) | O(L log N) | A prefix exists if the first word ≥ prefix starts with it |

## Common mistakes

- Leaving out the end-of-word flag, so `search("app")` is `True` after inserting only "apple".
- Setting the flag on the wrong node (for instance the parent of the last letter).
- Sharing one dictionary between all nodes: `children = {}` written at class level, or a
  mutable default argument, is created once and shared. Create the dict inside `__init__`.
- Confusing the two queries: `search` needs the flag, `startsWith` must not look at it.

## Pattern takeaway

**Many strings, questions about prefixes → trie.** One node per distinct prefix, a dict of
children, an end flag. The next two problems reuse exactly this structure and only change how
the walk is done.
