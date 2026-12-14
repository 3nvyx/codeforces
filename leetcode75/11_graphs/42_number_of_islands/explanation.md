# Explanation: 42. Number of Islands

## Intuition

The grid is a graph in disguise. Land cells are nodes, and two land cells share an edge when they
are side by side. "How many islands?" is "how many connected components?".

The standard way to count components: walk over all nodes, and each time you find one you have
not visited, you have discovered a new component. Immediately visit **all** of it, so that none of
its other cells can trigger a second count later.

## Approach

1. Loop over every cell `(r, c)`.
2. If it is `"1"`, add 1 to the answer and flood-fill from it:
   - put the cell in a queue and overwrite it with `"0"`;
   - repeatedly pop a cell, look at its 4 neighbours, and for every neighbour that is inside the
     grid and still `"1"`, overwrite it with `"0"` and push it.
3. When the scan ends, the counter is the number of islands.

Overwriting land with water is the "visited" mark. Why is the count right? Every island is
counted at least once, because the scan reaches each of its cells and one of them is reached
first. It is counted at most once, because the fill started at that first cell erases the entire
island (everything connected to it) before the scan moves on.

## Walkthrough

```
1 1 0
0 1 0
0 0 1
```

| Scan position | Cell | Action | Grid after | Count |
|---------------|------|--------|-----------|-------|
| (0,0) | `1` | new island; fill sinks (0,0), (0,1), (1,1) | `000 / 000 / 001` | 1 |
| (0,1) … (2,1) | `0` | skip (water, or land already sunk) | unchanged | 1 |
| (2,2) | `1` | new island; fill sinks (2,2) | `000 / 000 / 000` | 2 |

Answer: 2. The cell (2,2) touches (1,1) only diagonally, so it is its own island.

## Complexity

- **Time:** O(m·n). The scan looks at every cell once, and each land cell is pushed and popped at
  most once across all fills.
- **Space:** O(min(m, n)) for the BFS queue in the worst case, O(m·n) for a DFS stack (one long
  snake-shaped island).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| BFS flood fill (this one) | O(m·n) | O(min(m, n)) | No recursion limit problems |
| Iterative DFS (explicit stack) | O(m·n) | O(m·n) | Same code with `stack.pop()` |
| Recursive DFS | O(m·n) | O(m·n) | Shortest to write, but a 300 × 300 all-land grid recurses 90,000 deep and crashes in Python |
| Union-Find | O(m·n·α) | O(m·n) | Union each land cell with its right and lower land neighbour, count the roots |

The tests in this kit keep every island small or thin enough that a recursive DFS also passes,
but on LeetCode or in an interview you should know why the iterative version is safer.

## Common mistakes

- Comparing with the integer `1`. The cells are strings, so `grid[r][c] == 1` is always `False`.
- Marking a cell as visited when it is **popped** instead of when it is **pushed**. The same cell
  then gets pushed by several neighbours and the queue blows up.
- Forgetting a direction (only going right and down). A U-shaped island gets counted twice.
- Counting diagonal neighbours as connected.
- Keeping visited cells in a `list`. `x in some_list` is O(n), which turns the whole thing into
  O((m·n)²).
- Bounds checks in the wrong order: test `0 <= nr < rows` before indexing `grid[nr][nc]`. A
  negative index does not raise in Python, it silently wraps to the other side of the grid.

## Pattern takeaway

**Count connected components = scan + flood fill + mark visited.** The same loop solves "number
of provinces", "max area of island" (return the size of each fill) and Connected Components
(problem 47), where the graph is given as an edge list instead of a grid.
