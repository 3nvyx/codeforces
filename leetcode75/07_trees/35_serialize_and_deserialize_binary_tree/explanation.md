# Explanation: 35. Serialize and Deserialize Binary Tree

## Intuition

A list of values alone cannot be turned back into a tree, because many shapes share the same
list. What is missing is the position of the gaps. If you also write down every *missing* child,
a preorder listing becomes unambiguous. Read it token by token:

- `#` means "this subtree is empty", and that subtree is finished;
- a number means "a node with this value; its complete left subtree comes next, and its
  complete right subtree comes right after that".

Each token tells the reader exactly what to expect next, so the reader can never get lost. The
decoder is the encoder run backwards: it consumes tokens in the same order the encoder
produced them.

A separator between tokens is needed because values can have several digits and a minus sign.

## Approach

**serialize**

1. Walk the tree in preorder with a helper that appends tokens to a list.
2. `None` → append `"#"`. Node → append `str(node.val)`, then walk left, then walk right.
3. Return `",".join(tokens)`.

**deserialize**

1. `tokens = iter(data.split(","))`.
2. `build()`: take the next token. If it is `"#"`, return `None`. Otherwise create a node with
   `int(token)`, set `node.left = build()`, then `node.right = build()`, and return the node.
3. Return `build()`.

The empty tree becomes the single token `"#"` and comes back as `None` without special handling.

## Walkthrough

`root = [1, 2, 3, None, None, 4, 5]` serializes to `1,2,#,#,3,4,#,#,5,#,#`.

Decoding:

| Token read | Meaning |
|------------|---------|
| `1` | node 1; now build its left subtree |
| `2` | node 2 (left child of 1); now its left subtree |
| `#` | 2 has no left child |
| `#` | 2 has no right child → node 2 is complete, back in node 1: build its right subtree |
| `3` | node 3 (right child of 1) |
| `4` | node 4 (left child of 3) |
| `#`, `#` | 4 is a leaf |
| `5` | node 5 (right child of 3) |
| `#`, `#` | 5 is a leaf; everything is complete |

## Complexity

- **Time:** O(n) for each direction. Every node and every gap is written once and read once.
- **Space:** O(n) for the string and token list (a tree with n nodes has n + 1 gaps), plus O(h)
  recursion stack.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Preorder DFS with gap markers (this one) | O(n) | O(n) | Shortest code |
| Level order (BFS) with gap markers | O(n) | O(n) | The format LeetCode itself prints; no recursion, slightly more code |
| Preorder + inorder lists (problem 33) | O(n) | O(n) | Breaks when values repeat, so it is not usable here |

## Common mistakes

- No separator: `12` and `1`, `2` look the same, and `-` becomes ambiguous.
- Leaving out the gap markers, or writing them for only one of the two children.
- Using `tokens.pop(0)` on a list while decoding: every pop shifts the whole list, O(n²) in
  total. Use an iterator, an index, or a `deque`.
- Building the string with repeated `+=`. Collect the pieces in a list and `join` once.
- Storing the tree on `self` and returning it from `deserialize`. The tests call the two
  methods on different objects and wipe the original tree.
- Special-casing the empty tree as `""` and then calling `int("")`. With gap markers the empty
  tree is just `"#"`.

## Pattern takeaway

**A traversal plus explicit "nothing here" markers pins down a tree completely.** The same idea
is behind comparing trees by serialization (problem 28) and behind any format where a reader
must know where a nested structure ends.
