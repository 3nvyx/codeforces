# Explanation: 54. Decode Ways

## Intuition

Every decoding ends with a last piece, and that piece is one digit or two digits long. Group all
decodings of a prefix by that last piece:

- last piece = the single digit `d`: allowed if `d` is `1`–`9`. What comes before it is any
  decoding of the prefix that is one character shorter.
- last piece = two digits `cd`: allowed if `10 <= cd <= 26`. What comes before it is any decoding
  of the prefix that is two characters shorter.

With `ways(i)` = number of decodings of `s[:i]`:

```
ways(i) = (ways(i-1) if s[i-1] != "0" else 0)
        + (ways(i-2) if "10" <= s[i-2:i] <= "26" else 0)
```

and `ways(0) = 1`: there is exactly one way to decode nothing. That base case is what makes a
valid first piece count once.

Zeros need no special handling beyond those two conditions. A `0` can never stand alone, so the
first term vanishes; it survives only as the second digit of `10` or `20`. If neither works,
`ways(i)` is 0 and the zero propagates to the end.

## Approach

1. `ways_prev, ways_curr = 1, 1` standing for `ways(i-1)` and `ways(i)` at `i = 0` (the value
   of `ways_prev` is never used at the first character because of the `i > 0` check).
2. For each index `i`:
   - `ways_next = 0`
   - if `s[i] != "0"`: `ways_next += ways_curr`
   - if `i > 0` and `"10" <= s[i-1:i+1] <= "26"`: `ways_next += ways_prev`
   - shift: `ways_prev, ways_curr = ways_curr, ways_next`
3. Return `ways_curr`.

Comparing two-character digit strings with `<=` works because strings of equal length made of
digits sort the same way as the numbers they spell. `"10" <= pair` also rejects a leading zero
(`"06" < "10"`).

## Walkthrough

`s = "2106"`

| i | s[i] | single ok? | pair | pair ok? | ways_next | (ways_prev, ways_curr) after |
|---|------|-----------|------|----------|-----------|------------------------------|
| start | | | | | | (1, 1) |
| 0 | 2 | yes → +1 | none | | 1 | (1, 1) |
| 1 | 1 | yes → +1 | 21 | yes → +1 | 2 | (1, 2) |
| 2 | 0 | no | 10 | yes → +1 | 1 | (2, 1) |
| 3 | 6 | yes → +1 | 06 | no | 1 | (1, 1) |

Answer: 1, the decoding `2|10|6`. At `i = 2` the count drops from 2 to 1 because the zero forces
the `1` before it into the pair `10`, which kills the decoding that had used `21`.

## Complexity

- **Time:** O(n). Constant work per character.
- **Space:** O(1). Two running values.

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Plain recursion on "take 1 or take 2" | exponential | O(n) | Makes about as many calls as there are decodings: up to billions |
| Recursion + memo on the index | O(n) | O(n) | Top-down version of the same recurrence |
| Table `dp[0..n]` | O(n) | O(n) | Bottom-up; shrink to two variables |

## Common mistakes

- Treating `0` like any other digit. `"0"` alone is invalid, `"06"` is invalid, `"30"` is
  invalid; only `"10"` and `"20"` use a zero.
- Checking the pair with `int(pair) <= 26` only. That accepts `"06"` (= 6) and `"00"`. The pair
  needs a lower bound of 10.
- Base case `ways(0) = 0`. Then nothing ever becomes non-zero. The empty prefix must count as 1.
- Returning early with 0 only when `s[0] == "0"` and missing zeros later on (`"100"`, `"230"`).
- Plain recursion without memoization: correct but far too slow for long strings of 1s and 2s.

## Pattern takeaway

**Counting DP over a string prefix:** `ways(i)` = sum over the valid last pieces of `ways(i -
len(piece))`, with `ways(0) = 1`. It is Climbing Stairs (problem 49) where each step size must
pass a validity check, and the same frame counts sentence splits in Word Break (problem 57).
