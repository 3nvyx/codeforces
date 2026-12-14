# 04. Group Anagrams

**LeetCode 49** · Medium · Arrays & Hashing

## Problem

You are given a list of strings `strs`. Put the strings that are anagrams of each other into the
same group, and return the list of groups.

Two strings are anagrams when one can be rearranged into the other (same letters, same counts).

- The groups can be returned in any order.
- The strings inside a group can be in any order.
- If a string appears several times in the input, it must appear that many times in its group.

## Examples

```
Input:  strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
Output: [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
```

```
Input:  strs = [""]
Output: [[""]]        # the empty string is a valid string and forms its own group
```

```
Input:  strs = ["a"]
Output: [["a"]]
```

## Constraints

- `1 <= len(strs) <= 10_000`
- `0 <= len(strs[i]) <= 100`
- strings contain only lowercase English letters

## Your task

Fill in `Solution.groupAnagrams` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 4
```

Stuck? Go in this order: `./lc hint 4` → `explanation.md` → `reference.py`.
