# Hints: 33. Construct Binary Tree from Preorder and Inorder Traversal

Open one at a time (click in Markdown preview, or `./lc hint 33`).

<details>
<summary>Hint 1</summary>

One of the two lists tells you immediately which value is the root of the whole tree. Find that
value in the *other* list and look at what lies on each side of it.

</details>

<details>
<summary>Hint 2</summary>

The first value of `preorder` is the root. In `inorder`, everything to the left of the root is
the left subtree and everything to the right is the right subtree. Each side is a smaller copy
of the same problem, so recurse. To find the root's position in `inorder` instantly, build a
dictionary from value to index once, up front.

</details>

<details>
<summary>Hint 3</summary>

Write `build(lo, hi)`, which builds the subtree made of `inorder[lo..hi]`. An empty range gives
`None`. Otherwise take the next unused value of `preorder` as the root, look up its index `mid`
in `inorder`, build the left child from `(lo, mid - 1)` and then the right child from
`(mid + 1, hi)`. Building left before right is what keeps "the next unused preorder value"
correct, because preorder lists a node's whole left subtree before its right subtree.

</details>
