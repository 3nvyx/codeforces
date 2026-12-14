# Explanation: 04. Group Anagrams

## Intuition

Anagrams differ only in letter order. If you map every word to a canonical form that ignores order
(a *signature*), all anagrams collapse onto the same signature. Grouping then becomes "bucket by
key", which is what a dictionary does.

## Approach

1. Create `groups`, a dictionary: signature → list of words.
2. For each word, count its letters into a list of 26 integers and turn that list into a tuple.
3. Append the word to `groups[signature]`.
4. Return `list(groups.values())`.

Signature choices:

- **Letter counts** (reference): `(1, 0, 0, 0, 1, ..., 1, ...)`. O(k) per word of length k.
- **Sorted letters**: `"".join(sorted(word))`. O(k log k) per word, shorter to write, and just as
  acceptable in an interview.

## Walkthrough

`strs = ["eat", "tea", "tan", "ate", "nat", "bat"]`, using sorted letters as the signature:

| word | signature | groups after |
|------|-----------|--------------|
| eat | aet | `{aet: [eat]}` |
| tea | aet | `{aet: [eat, tea]}` |
| tan | ant | `{aet: [eat, tea], ant: [tan]}` |
| ate | aet | `{aet: [eat, tea, ate], ant: [tan]}` |
| nat | ant | `{aet: [eat, tea, ate], ant: [tan, nat]}` |
| bat | abt | `{..., abt: [bat]}` |

## Complexity

With n words of length at most k:

- **Time:** O(n · k) with count signatures, O(n · k log k) with sorted signatures.
- **Space:** O(n · k) to store the groups.

## Common mistakes

- Using a `list` as a dictionary key: `TypeError: unhashable type: 'list'`. Convert to a `tuple`.
- Building the count signature as a plain string like `"1011"` without a separator. Counts of 10
  or more make different words collide (`"1" + "10"` vs `"11" + "0"`). A tuple avoids this, or join
  with a separator such as `"#"`.
- Using `set(word)` or `frozenset(word)` as the signature. It loses counts, so `"aab"` and `"abb"`
  end up together.
- Comparing each word against every existing group (O(n²) comparisons). Hash the signature instead.
- Deduplicating: a word that appears twice in the input must appear twice in the output.

## Pattern takeaway

**To group items by an equivalence, hash a canonical form.** Find a function that gives equal
output for "equivalent" items, then use its output as a dictionary key.
