from collections import Counter


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        need = Counter(t)           # need[c] > 0: window still lacks c; < 0: it has spare c
        missing = len(t)            # required characters still absent (duplicates counted)
        best_start, best_len = 0, len(s) + 1        # len(s) + 1 means "no window found yet"
        left = 0
        for right, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1        # this copy of ch was actually required
            need[ch] -= 1
            while missing == 0:     # window covers t: record it, then try to shrink it
                if right - left + 1 < best_len:
                    best_start, best_len = left, right - left + 1
                need[s[left]] += 1
                if need[s[left]] > 0:
                    missing += 1    # just gave up a character that t requires
                left += 1
        if best_len > len(s):
            return ""
        return s[best_start:best_start + best_len]
