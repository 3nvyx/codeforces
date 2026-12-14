# Codeforces

Solutions organised by contest number: `<contest>/<problem>.cpp`.

## Layout

```
codeforces/
  templates/template.cpp   # starting point for every solution
  cf                       # helper script (new / run / test)
  1700/A.cpp
  1701/A.cpp
  1701/B.cpp
```

## Workflow

```bash
./cf new 1702 A          # create 1702/A.cpp from the template
./cf run 1702 A          # compile with -O2 -Wall -DLOCAL and run (stdin)
./cf test 1702 A         # run on 1702/A.in, diff against 1702/A.out if present
```

Sample inputs go in `<contest>/<problem>.in` and expected outputs in `<contest>/<problem>.out`.
`dbg(...)` prints to stderr only when compiled with `-DLOCAL`, so it is safe to leave in submissions.

## Interview practice (offline)

`leetcode75/` is a separate Python kit: the NeetCode 75 grouped by pattern, with tests, hints,
explanations and reference solutions. See [leetcode75/README.md](leetcode75/README.md).

```bash
leetcode75/lc next       # first unsolved problem
leetcode75/lc test 1     # check your solution
```

## Stats

| Metric        | Value |
|---------------|-------|
| Solved        | 0     |
| Current streak| 0 days|
| Best streak   | 0 days|
| Rating        | -     |

## Log

| Date       | Problem | Rating | Tags | Notes |
|------------|---------|--------|------|-------|
|            |         |        |      |       |
