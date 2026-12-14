# Explanation: 45. Course Schedule

## Intuition

Turn the pairs into a directed graph: an edge `b → a` for each `[a, b]`. A valid study plan is an
order of the nodes in which every edge points forward (a *topological order*). Such an order
exists exactly when the graph has no directed cycle.

Kahn's algorithm builds the order the way a student would: at any moment, take any course whose
prerequisites are all done. Taking it may unlock others. If you ever get stuck with courses left
over, each leftover course is waiting for another leftover course, and following those "waiting
for" links must eventually loop: a cycle.

## Approach

1. `unlocks[b]` = courses that list `b` as a prerequisite. `waiting_on[a]` = number of
   prerequisites of `a` (its in-degree).
2. Queue every course with `waiting_on == 0`.
3. Pop a course, increment `taken`. For each course it unlocks, decrement `waiting_on`; if it
   reaches 0, enqueue it.
4. Return `taken == numCourses`.

Why a cycle is never taken: for a course on a cycle to reach count 0, the previous course on the
cycle must be taken first, which needs the one before it, and so on around the loop back to the
course itself. None of them can go first.

## Walkthrough

`numCourses = 4`, `prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]`

Edges: `0 → 1`, `0 → 2`, `1 → 3`, `2 → 3`. `waiting_on = [0, 1, 1, 2]`.

| Step | Queue before | Pop | Counts after | Newly ready | taken |
|------|--------------|-----|--------------|-------------|-------|
| 1 | `[0]` | 0 | `[0, 0, 0, 2]` | 1, 2 | 1 |
| 2 | `[1, 2]` | 1 | `[0, 0, 0, 1]` | none | 2 |
| 3 | `[2]` | 2 | `[0, 0, 0, 0]` | 3 | 3 |
| 4 | `[3]` | 3 | unchanged | none | 4 |

`taken == 4` → `True`. Add the pair `[0, 3]` and course 0 starts with count 1: the queue is empty
from the start, `taken == 0` → `False`.

## Complexity

- **Time:** O(V + E). Every course is enqueued at most once and every pair is processed once when
  its prerequisite is popped.
- **Space:** O(V + E) for the adjacency lists, the counts and the queue.

## Other approaches

**DFS with three colours** (same complexity):

```python
WHITE, GRAY, BLACK = 0, 1, 2      # unvisited, on the current path, completely explored

def has_cycle(course):
    if color[course] == GRAY:     # came back to something still on the path
        return True
    if color[course] == BLACK:    # already proven safe, do not explore again
        return False
    color[course] = GRAY
    if any(has_cycle(nxt) for nxt in graph[course]):
        return True
    color[course] = BLACK
    return False
```

Call it from every course. The `BLACK` state is essential: without it the DFS re-explores the
same sub-graph once per path that leads into it, which is exponential on the "ladder" test
(2000 courses, 2^999 paths). The recursive version goes as deep as the longest prerequisite
chain; Kahn's algorithm has no recursion.

## Common mistakes

- Only two states (visited / not visited). Reaching an already *finished* node again is normal
  in a diamond `0 → 1 → 3`, `0 → 2 → 3` and is not a cycle. Only a node on the *current path*
  proves one.
- Forgetting to mark nodes as finished, which gives the exponential blow-up above.
- Starting the search only from course 0. The graph can be disconnected.
- Mixing up the pair direction. For this yes/no question a cycle is a cycle either way, but in
  Course Schedule II (return the order) a reversed edge gives a reversed answer.
- Returning `None` or a count instead of a real `bool`.

## Pattern takeaway

**"Can these dependencies be satisfied?" = cycle detection in a directed graph = topological
sort.** Kahn's algorithm (in-degree counts + queue) is the version to know by heart; it also
produces the order itself, which is what Alien Dictionary (problem 48) needs.
