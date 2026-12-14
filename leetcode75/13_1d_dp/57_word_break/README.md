# 57. Word Break

**LeetCode 139** · Medium · 1-D Dynamic Programming

## Problem

You are given a string `s` and a list of words `wordDict` (the dictionary). Return `True` if `s`
can be cut into pieces so that **every piece is a dictionary word**, and `False` otherwise.

- The pieces must cover all of `s`, in order, with nothing left over and no overlaps.
- A dictionary word may be used any number of times.
- You do not have to use every dictionary word.

## Examples

```
Input:  s = "leetcode", wordDict = ["leet", "code"]
Output: True          # "leet" + "code"
```

```
Input:  s = "applepenapple", wordDict = ["apple", "pen"]
Output: True          # "apple" + "pen" + "apple": a word can be reused
```

```
Input:  s = "catsandog", wordDict = ["cats", "dog", "sand", "and", "cat"]
Output: False         # "cats" + "and" leaves "og"; "cat" + "sand" leaves "og"
```

```
Input:  s = "cars", wordDict = ["car", "ca", "rs"]
Output: True          # "ca" + "rs". Taking the longest match "car" first leaves "s" and fails
```

## Constraints

- `1 <= len(s) <= 300`
- `1 <= len(wordDict) <= 1000`
- `1 <= len(wordDict[i]) <= 20`
- `s` and all words consist of lowercase English letters
- all words in `wordDict` are distinct

## Your task

Fill in `Solution.wordBreak` in `solution.py`, then press **Cmd+Shift+B** or run:

```bash
./lc test 57
```

Stuck? Go in this order: `./lc hint 57` → `explanation.md` → `reference.py`.
