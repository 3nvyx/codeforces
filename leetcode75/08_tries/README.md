# 08 · Tries

## The pattern

A trie (prefix tree) stores strings letter by letter along paths from a root. Each node stands
for one prefix; words with the same beginning share the nodes of that beginning. A flag on a
node says "a complete word ends here".

Following a string through the trie takes one step per letter, no matter how many words are
stored. That is the whole point: the cost depends on the length of the query, not on the size
of the dictionary.

## Reach for it when

- you need "does any stored word start with ...?" (a hash set cannot answer that quickly)
- many words must be matched at once against a pattern, a stream or a grid
- a search can be cut off as soon as the letters so far are not the beginning of any word
- lookups contain wildcards that match any single letter

## Templates

```python
# 1. Node-based trie
class TrieNode:
    def __init__(self):
        self.children = {}        # letter -> TrieNode
        self.is_word = False

root = TrieNode()

def insert(word):
    node = root
    for ch in word:
        if ch not in node.children:
            node.children[ch] = TrieNode()
        node = node.children[ch]
    node.is_word = True

def walk(text):                   # node reached by following text, or None
    node = root
    for ch in text:
        node = node.children.get(ch)
        if node is None:
            return None
    return node

# search(word):       node = walk(word);  node is not None and node.is_word
# startsWith(prefix): walk(prefix) is not None

# 2. Wildcard: branch over all children (DFS with backtracking)
def match(node, i, pattern):
    if i == len(pattern):
        return node.is_word
    if pattern[i] == ".":
        return any(match(child, i + 1, pattern) for child in node.children.values())
    child = node.children.get(pattern[i])
    return child is not None and match(child, i + 1, pattern)

# 3. Compact trie from nested dicts; "$" marks the end and stores the word
trie = {}
for word in words:
    node = trie
    for ch in word:
        node = node.setdefault(ch, {})
    node["$"] = word

# 4. Walk a grid and the trie together
def explore(r, c, parent):
    ch = board[r][c]
    node = parent[ch]             # caller made sure ch is in parent
    if "$" in node:
        found.append(node.pop("$"))
    board[r][c] = "#"             # mark
    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
        if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node:
            explore(nr, nc, node)
    board[r][c] = ch              # unmark
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 36 | Implement Trie (Prefix Tree) | 208 | Medium | dict of children + end-of-word flag |
| 37 | Design Add and Search Words Data Structure | 211 | Medium | trie, and a DFS over all children at each `.` |
| 38 | Word Search II | 212 | Hard | walk the board and a trie of all words together |

## Python tools worth knowing cold

- `dict.get(key)` returns `None` instead of raising when the key is missing
- `dict.setdefault(key, {})` returns the existing child or creates and returns a new one
- `any(generator)` stops at the first `True`: natural for "does some child match?"
- Create per-node containers inside `__init__`; a `children = {}` at class level is shared by
  every node
- `__slots__ = ("children", "is_word")` saves memory when a trie has very many nodes
