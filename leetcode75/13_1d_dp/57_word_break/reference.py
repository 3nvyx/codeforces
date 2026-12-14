from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        # breakable[i] is True when the prefix s[:i] can be split into dictionary words
        breakable = [False] * (n + 1)
        breakable[0] = True                      # the empty prefix needs no words
        for end in range(1, n + 1):
            for word in wordDict:
                start = end - len(word)
                # s[:end] works if some word is its last piece and the rest s[:start] works.
                if start >= 0 and breakable[start] and s.startswith(word, start):
                    breakable[end] = True
                    break
        return breakable[n]
