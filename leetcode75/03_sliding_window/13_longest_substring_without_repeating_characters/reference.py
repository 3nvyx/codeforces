class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = {}      # character -> index of its most recent occurrence
        left = 0            # the window s[left..right] never contains a repeat
        best = 0
        for right, ch in enumerate(s):
            # Only an earlier copy that is still inside the window counts as a repeat.
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1
            last_seen[ch] = right
            best = max(best, right - left + 1)
        return best
