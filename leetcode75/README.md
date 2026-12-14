# NeetCode 75, offline

75 interview problems in Python, grouped by pattern, with tests, hints, explanations and reference
solutions. Everything runs locally: no internet needed once `.venv/` exists.

## Quick start

```bash
cd leetcode75
./lc next          # shows the first unsolved problem
./lc test 1        # run your solution.py against the tests
```

In Cursor: open a problem's `solution.py` and press **Cmd+Shift+B**. It tests the problem whose
file is in the active tab. More tasks (hint, reset, status, show print output) are under
**Terminal → Run Task...**.

## The loop for each problem

1. Read the problem's `README.md` (Cmd+Shift+V renders it).
2. Write your code in `solution.py`.
3. Cmd+Shift+B (or `./lc test N`). Each failing case shows the input, the expected value and what
   you returned. A solution that is too slow is stopped after 2 seconds per case (a few large
   cases use a tighter or looser limit; the problem's README says so).
4. Stuck? Escalate one step at a time:
   `./lc hint N` (one hint per call) → `explanation.md` → `reference.py`.
5. Solved it? Read `explanation.md` anyway and compare with `reference.py`. Then `./lc next`.

Before starting a group, read the group's `README.md`: it describes the pattern, when to reach for
it, and gives code templates.

## Commands

| Command | What it does |
|---------|--------------|
| `./lc list` | All 75 problems by group |
| `./lc test 12` | Test problem 12 (`./lc test two_sum` works too) |
| `./lc test 12 -s` | Same, and show your `print()` output |
| `./lc test 12 -x` | Stop at the first failing case |
| `./lc test 12 --all` | Full details for every failing case (default: first 3) |
| `./lc run 12` | Run `solution.py` as a plain script, for your own experiments |
| `./lc hint 12` | Reveal the next hint (`./lc hint 12 2` for a specific one) |
| `./lc ref 12` | Run the tests against the reference solution |
| `./lc status` | Solved / unsolved per group |
| `./lc next` | First unsolved problem |
| `./lc reset 12` | Save your attempt as `solution.prev.py` and restore the empty stub |
| `./lc open 12` | Open the problem and your solution in Cursor |
| `./lc setup` | Recreate `.venv` with pytest (**needs internet**) |

Plain pytest works too: `.venv/bin/python -m pytest 01_arrays_hashing/03_two_sum`.

## What is in a problem folder

| File | Purpose |
|------|---------|
| `README.md` | The problem, examples, constraints |
| `solution.py` | **Your code goes here.** Signatures match LeetCode, so it pastes straight in later |
| `test_solution.py` | The test cases |
| `hints.md` | Three hints, from a nudge to an outline |
| `explanation.md` | Intuition, approach, walkthrough, complexity, common mistakes |
| `reference.py` | A reference solution |

`ListNode`, `TreeNode` and `Node` (the LeetCode data structures) live in `lib/lckit.py` and are
already imported in the stubs that need them.

## Tips

- Debug with `print()` and `./lc test N -s`, or put experiments under
  `if __name__ == "__main__":` in `solution.py` and use `./lc run N`.
- The problem statements are written in this kit's own words; each README gives the LeetCode
  number so you can submit the same code on the site later.
- Do a problem again a few days later (`./lc reset N`). Re-solving from a blank file is where the
  pattern sticks.

## Problems

<!-- INDEX -->
