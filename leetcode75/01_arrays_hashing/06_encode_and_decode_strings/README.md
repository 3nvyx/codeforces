# 06. Encode and Decode Strings

**LeetCode 271** (premium) · Medium · Arrays & Hashing

## Problem

Design a way to pack a list of strings into **one** string, and to unpack that one string back into
the original list. Think of sending the list over a network connection that can only carry a single
string.

Implement a class `Codec` with two methods:

- `encode(strs)` takes a list of strings and returns a single string.
- `decode(s)` takes a string produced by `encode` and returns the original list.

For every list `strs`, `decode(encode(strs))` must equal `strs` exactly: same strings, same order,
same number of them.

Rules:

- The strings can contain **any** characters: digits, spaces, punctuation, `#`, `,`, newlines,
  non-English letters. There is no "safe" character that never appears.
- Strings may be empty, and the list itself may be empty. `[]` and `[""]` are different lists and
  must decode differently.
- `encode` and `decode` are called on **different** `Codec` objects, so you cannot keep the list in
  an attribute. Everything must travel inside the encoded string.
- The format is entirely up to you. The tests only check the round trip.
- No shortcuts through serialisation libraries (`json`, `pickle`, `repr`/`eval`, ...). Building the
  format yourself is the whole exercise.

## Examples

```
Input:  strs = ["neet", "code", "love", "you"]
decode(encode(strs)) -> ["neet", "code", "love", "you"]
```

```
Input:  strs = ["we", "say", ":", "yes"]
decode(encode(strs)) -> ["we", "say", ":", "yes"]
```

```
Input:  strs = [""]          ->  [""]
Input:  strs = []            ->  []
Input:  strs = ["a,b", "#"]  ->  ["a,b", "#"]     # your separator may appear in the data
```

## Constraints

- `0 <= len(strs) <= 200`
- `0 <= len(strs[i]) <= 200`
- `strs[i]` may contain any character

## Your task

Fill in `Codec.encode` and `Codec.decode` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 6
```

Stuck? Go in this order: `./lc hint 6` → `explanation.md` → `reference.py`.
