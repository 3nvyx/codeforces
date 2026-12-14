# 45. Course Schedule

**LeetCode 207** · Medium · Graphs

## Problem

You have to take `numCourses` courses, labelled `0` to `numCourses - 1`. Some courses have
prerequisites. Each entry `prerequisites[i] = [a, b]` means: **course `b` must be finished before
you may take course `a`**.

Return `True` if there is some order in which you can finish every course, and `False` if the
prerequisites make that impossible.

It is impossible exactly when the requirements go around in a circle, for example "0 needs 1"
together with "1 needs 0". A course that lists itself (`[2, 2]`) is the shortest such circle.
Courses that appear in no pair have no requirements at all.

## Examples

```
Input:  numCourses = 2, prerequisites = [[1, 0]]
Output: True          # take 0, then 1
```

```
Input:  numCourses = 2, prerequisites = [[1, 0], [0, 1]]
Output: False         # each course waits for the other
```

```
Input:  numCourses = 4, prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
Output: True          # e.g. 0, 1, 2, 3. Course 3 is reached along two routes; that is not a circle
```

```
Input:  numCourses = 4, prerequisites = [[1, 0], [3, 2], [2, 3]]
Output: False         # 0 and 1 are fine, but 2 and 3 block each other
```

## Constraints

- `1 <= numCourses <= 2000`
- `0 <= len(prerequisites) <= 5000`
- `prerequisites[i]` has exactly two values, both in `0 .. numCourses - 1`
- every pair in `prerequisites` is distinct

## Your task

Fill in `Solution.canFinish` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 45
```

Stuck? Go in this order: `./lc hint 45` → `explanation.md` → `reference.py`.
