# Explanation: 16. Valid Parentheses

## Intuition

Brackets nest. When a closing bracket arrives, the only bracket it may close is the most
recently opened one that is still open; anything else would mean two pairs cross each other.
"The most recent one that is still waiting" is what a stack hands you: openers go on top, and a
closer either matches the top or the string is invalid.

## Approach

1. `pairs` maps each closing bracket to the opener it needs. `stack` is empty.
2. For each character `ch`:
   - opening bracket: push it;
   - closing bracket: if the stack is empty, there is nothing to close → `False`. Otherwise
     pop the top; if it is not `pairs[ch]`, the types do not match → `False`.
3. After the loop return `True` only if the stack is empty.

Why it is correct: at every moment the stack holds exactly the brackets that are open and not
yet closed, in the order they were opened. The rules say a closer must pair with the last of
those, which is the top. If every closer passes that test and nothing is left open at the end,
every bracket has been paired with the right partner; if any test fails, a rule is broken.

## Walkthrough

`s = "{[]}"` and then `s = "([)]"`

| ch | stack before | action | stack after |
|----|--------------|--------|-------------|
| `{` | empty | push | `{` |
| `[` | `{` | push | `{ [` |
| `]` | `{ [` | pop `[`, matches | `{` |
| `}` | `{` | pop `{`, matches | empty → `True` |

| ch | stack before | action | stack after |
|----|--------------|--------|-------------|
| `(` | empty | push | `(` |
| `[` | `(` | push | `( [` |
| `)` | `( [` | pop `[`, but `)` needs `(` | → `False` |

## Complexity

- **Time:** O(n). One pass; push and pop are O(1).
- **Space:** O(n) for the stack in the worst case (a string of only openers).

## Other approaches

| Approach | Time | Space | Note |
|----------|------|-------|------|
| Repeatedly delete `()`, `[]`, `{}` until nothing changes | O(n²) | O(n) | Works, and passes at 10,000 characters because the deleting runs in C, but it is not what the problem is testing |
| Three counters, one per bracket type | O(n) | O(1) | **Wrong**: accepts `([)]` |
| Stack (this one) | O(n) | O(n) | |

## Common mistakes

- Popping without checking for an empty stack: `")"` raises `IndexError` instead of returning
  `False`.
- Returning `True` at the end without checking that the stack is empty: `"("` and `"(("` slip
  through.
- Using counters, which track how many but not in which order.
- Mapping in the wrong direction (opener → closer) and then comparing against the wrong thing.
  Pick one direction and say it out loud: "closer → the opener it needs".

## Pattern takeaway

**"Match with the most recent unresolved item" → stack.** Push while things are waiting, pop
when something arrives that resolves the top. The same shape solves expression evaluation and
every "next greater element" problem.
