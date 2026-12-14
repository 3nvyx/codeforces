# Explanation: 06. Encode and Decode Strings

## Intuition

The decoder needs to know where each string stops. There are two ways to mark a boundary:

1. **A delimiter** between strings. This fails here, because any delimiter you choose can also
   occur inside a string, and then the decoder splits in the wrong place.
2. **A length in front** of each string. The decoder reads "the next string has 4 characters",
   copies exactly 4 characters without looking at what they are, and is standing at the next length.

Option 2 cannot be confused by the data, because the data is never inspected, only counted.

## Approach

**Encode:** for each string `s`, emit `str(len(s)) + "#" + s`. Concatenate everything.

**Decode:** keep an index `i` into the encoded string.

1. Find the first `#` at or after `i`; call its position `j`.
2. `length = int(encoded[i:j])`.
3. The string is `encoded[j + 1 : j + 1 + length]`.
4. Set `i = j + 1 + length` and repeat while `i < len(encoded)`.

Why the `#` is needed at all: lengths have a variable number of digits. Without a terminator,
`"12abc..."` could mean length 1 followed by `"2"`, or length 12. The `#` ends the number.

Why a `#` in the data is harmless: when the decoder searches for `#`, it is always standing at the
start of a length field, which contains only digits. The first `#` it meets is therefore the real
terminator. Data characters are skipped by counting, never searched.

## Walkthrough

`strs = ["neet", "c#de", ""]` encodes to `"4#neet4#c#de0#"`.

| i | text from i | j (`#`) | length | string taken | new i |
|---|-------------|---------|--------|--------------|-------|
| 0 | `4#neet4#c#de0#` | 1 | 4 | `neet` | 6 |
| 6 | `4#c#de0#` | 7 | 4 | `c#de` | 12 |
| 12 | `0#` | 13 | 0 | `` (empty) | 14 → end |

Edge cases fall out naturally: `[]` encodes to `""` (the loop never runs, giving `[]`), while
`[""]` encodes to `"0#"` (one iteration, giving `[""]`).

## Complexity

With m = total number of characters across all strings and n = number of strings:

- **Time:** O(m + n) for both encode and decode.
- **Space:** O(m + n) for the output.

## Other approaches

| Approach | Works? | Note |
|----------|--------|------|
| Join with a delimiter | No | Breaks when the delimiter is in the data; also cannot tell `[]` from `[""]` |
| Delimiter + escaping (`\` before special characters) | Yes | Correct but fiddly: every escape rule is a chance for a bug |
| Fixed-width length (e.g. always 4 digits) | Yes | No terminator needed, but caps the string length |
| Length + `#` prefix | Yes | The reference; simple and unlimited |

## Common mistakes

- Picking an "unlikely" delimiter. Unlikely is not impossible; the tests include `#`, `,`, `:`,
  newlines and backslashes.
- Using `encoded.split("#")`. That inspects the data. Decode with an index instead.
- Searching for `#` from the wrong position (for example from the start of the whole string each
  time), or forgetting to skip the `#` itself.
- Returning `[""]` for an empty list, or `[]` for a list holding one empty string.
- Storing the list on `self`. The decoder is a different object.

## Pattern takeaway

**To pack variable-length pieces into one stream, prefix each piece with its length.** Use this
whenever content is arbitrary and no character is safe as a separator. The same framing idea
appears in Serialize and Deserialize Binary Tree (problem 35).
