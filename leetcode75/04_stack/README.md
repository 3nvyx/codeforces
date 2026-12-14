# 04 · Stack

## The pattern

A stack is last-in, first-out: you can only add to the top and remove from the top. That is
exactly the right memory when the thing you need next is always the *most recent thing that is
still unresolved*: the latest bracket that has not been closed, the latest number waiting for
its operator, the latest day still waiting for a warmer one.

Each element is pushed once and popped at most once, so a pass that pushes and pops as it goes
is O(n) overall, even when a single step pops several items.

## Reach for it when

- things open and close and must nest properly (brackets, tags, function calls)
- an element has to wait for something that comes later, and the most recent waiter is resolved
  first ("next greater element", "days until warmer")
- you are evaluating or parsing an expression
- you need undo/backtrack behaviour, or want to turn recursion into a loop

## Templates

```python
# 1. Matching pairs
pairs = {")": "(", "]": "[", "}": "{"}        # closer -> the opener it needs
stack = []
for ch in s:
    if ch in pairs:
        if not stack or stack.pop() != pairs[ch]:
            return False
    else:
        stack.append(ch)
return not stack                               # nothing may be left open

# 2. Monotonic stack: for each element, the next larger one to its right
answer = [-1] * len(a)
stack = []                                     # indices still waiting for a larger value
for i, x in enumerate(a):
    while stack and a[stack[-1]] < x:
        answer[stack.pop()] = x                # x resolves everyone smaller on the stack
    stack.append(i)

# 3. Evaluate postfix (reverse Polish) notation
stack = []
for token in tokens:
    if token in "+-*/":
        b, a = stack.pop(), stack.pop()        # right operand is popped first
        stack.append(apply(token, a, b))
    else:
        stack.append(int(token))
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 16 | Valid Parentheses | 20 | Easy | push openers; each closer must match the top |

## Python tools worth knowing cold

- a plain `list` is the stack: `stack.append(x)` to push, `stack.pop()` to pop, `stack[-1]` to
  peek; all O(1)
- `if not stack:` tests for empty; `stack.pop()` on an empty list raises `IndexError`
- do not use `stack.pop(0)` or `stack.insert(0, x)`: those are O(n) (use `collections.deque`
  when you need both ends)
- a `dict` from closer to opener keeps bracket matching free of `if` chains
