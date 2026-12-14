class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}          # letter -> occurrences inside the window s[left..right]
        max_count = 0       # largest count of one letter in any window so far (never lowered)
        left = 0
        best = 0
        for right, ch in enumerate(s):
            count[ch] = count.get(ch, 0) + 1
            max_count = max(max_count, count[ch])
            # Everything except the most common letter must be replaced. If that needs more
            # than k replacements, slide the window: its length never shrinks, it only grows
            # when a higher max_count makes a longer window valid.
            if (right - left + 1) - max_count > k:
                count[s[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best
