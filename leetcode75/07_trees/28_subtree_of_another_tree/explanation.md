# Explanation: 28. Subtree of Another Tree

## Intuition

A subtree is fixed by its top node, and `root` has only `n` nodes. So try each node of `root` as
the top and ask the Same Tree question: "is everything under this node identical to `subRoot`?"
If any node says yes, the answer is `True`.

"Identical" must include the bottom: the Same Tree check only succeeds when both trees run out
of nodes at the same places, which is exactly the "all descendants" rule of a subtree.

## Approach

Helper `same(a, b)` (problem 27):

- if either is `None`, return whether both are `None`;
- otherwise the values must be equal, and `same` must hold for both pairs of children.

Main function `isSubtree(root, subRoot)`:

1. If `root` is `None`, return `False`: there are no candidates left here.
2. If `same(root, subRoot)`, return `True`.
3. Otherwise return `isSubtree(root.left, subRoot) or isSubtree(root.right, subRoot)`.

## Walkthrough

`root = [3, 4, 5, 1, 2]`, `subRoot = [4, 1, 2]`

| Candidate in `root` | `same(candidate, subRoot)` | Why |
|---------------------|----------------------------|-----|
| 3 | `False` | 3 ≠ 4 at the very top |
| 4 | `True`  | 4 = 4, then 1 = 1 and 2 = 2, and all four gaps below line up |

The search stops at the first `True`.

## Complexity

- **Time:** O(n · m) in the worst case (`n`, `m` = sizes of the two trees): each of the `n`
  candidates may need up to `m` comparisons. Usually a mismatch shows up after a node or two,
  so it runs much faster than that.
- **Space:** O(h) for the recursion stack, `h` being the height of `root`.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Same Tree check at every node (this one) | O(n · m) | O(h) | Standard interview answer |
| Serialize both trees to strings and look for one inside the other | O(n + m) with a linear-time substring search | O(n + m) | Needs a marker for every `None` and a separator in front of every value, see below |
| Hash every subtree bottom-up and compare hashes | O(n + m) | O(n + m) | Fast, more code |

## Common mistakes

- Stopping at the first node whose value equals `subRoot.val`. With repeated values (for example
  `root = [1, 1]`, `subRoot = [1]`), the first such node may fail while a later one matches.
- Accepting a match that only covers the top of a subtree. `root = [1, 2, 3]` does not contain
  `subRoot = [1, 2]`: under the 1 in `root` there is also a 3.
- Mixing the two recursions, for example calling `isSubtree(root.left, subRoot.left)`. Once you
  step down in `subRoot` you are in the Same Tree check and must stay in it.
- String matching without separators: the text for `[12]` contains the text for `[2]`. If you
  serialize, put a separator *before* each value (such as `",12"`), and write the gaps.

## Pattern takeaway

**Reuse a small tree function inside a tree walk.** "For every node, run a check on the subtree
below it" is a common shape; the cost is the product of the two walks unless you add hashing.
