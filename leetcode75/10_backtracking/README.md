# 10 · Backtracking

## The pattern

Backtracking builds a solution one decision at a time and explores the tree of all decisions
depth-first:

1. **choose** one option and add it to the partial solution,
2. **explore** everything that can follow from it (recursive call),
3. **un-choose**: undo the change, then try the next option.

A branch is abandoned as soon as it cannot lead to a valid solution (the sum is already too
large, the next letter does not match). One shared `path` or one shared board is modified and
restored, instead of copying the state at every step.

## Reach for it when

- the task says "return **all** combinations / subsets / permutations / arrangements"
- you must find whether **some** sequence of choices works, and choices constrain later ones
  (paths in a grid without reusing cells, placing queens, filling a puzzle)
- the limits are tiny (lengths around 10 to 40, boards around 6 × 6): a hint that an
  exponential search is expected
- a greedy choice or a formula does not exist, and you really have to try the options

## Templates

```python
# 1. Combinations (order does not matter): a start index, never look back
result, path = [], []
def backtrack(start, remaining):
    if remaining == 0:
        result.append(path[:])            # save a COPY
        return
    for i in range(start, len(nums)):
        if nums[i] > remaining:
            continue                      # (or break, if nums is sorted)
        path.append(nums[i])              # choose
        backtrack(i, remaining - nums[i]) # explore: i = may reuse, i + 1 = may not
        path.pop()                        # un-choose
backtrack(0, target)

# 2. Subsets: every node of the tree is an answer
def backtrack(start):
    result.append(path[:])
    for i in range(start, len(nums)):
        path.append(nums[i])
        backtrack(i + 1)
        path.pop()

# 3. Permutations (order matters): no start index, track what is used
def backtrack():
    if len(path) == len(nums):
        result.append(path[:])
        return
    for x in nums:
        if x in used:
            continue
        used.add(x); path.append(x)
        backtrack()
        path.pop(); used.remove(x)

# 4. Path in a grid without reusing cells: mark, explore, unmark
def search(r, c, i):
    if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
        return False
    if i == len(word) - 1:
        return True
    board[r][c] = "#"                     # choose (mark)
    found = (search(r + 1, c, i + 1) or search(r - 1, c, i + 1) or
             search(r, c + 1, i + 1) or search(r, c - 1, i + 1))
    board[r][c] = word[i]                 # un-choose (restore), also on success
    return found
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 40 | Combination Sum | 39 | Medium | start index: stay at `i` to reuse, never go back |
| 41 | Word Search | 79 | Medium | DFS on the grid, mark and unmark cells |

Related: Word Search II (problem 38, in the Tries group) is this grid search guided by a trie.

## Python tools worth knowing cold

- `path[:]` or `list(path)` to save a snapshot of a list that will keep changing
- `path.append(x)` / `path.pop()` as the choose / un-choose pair
- `any(...)` and `or` stop at the first success, which gives early exit for free
- neighbour loop: `for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1))`
- negative indexes do not fail in Python (`board[-1]` is the last row): check bounds first
- `nonlocal` if a nested function must rebind an outer variable (not needed for `append`)
