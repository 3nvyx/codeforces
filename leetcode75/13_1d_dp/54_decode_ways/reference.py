class Solution:
    def numDecodings(self, s: str) -> int:
        # ways_prev = ways to decode s[:i-1], ways_curr = ways to decode s[:i]
        ways_prev, ways_curr = 1, 1          # the empty prefix decodes in exactly one way
        for i in range(len(s)):
            ways_next = 0
            if s[i] != "0":                  # s[i] alone is a letter (1-9)
                ways_next += ways_curr
            if i > 0 and "10" <= s[i - 1:i + 1] <= "26":   # s[i-1..i] is a letter (10-26)
                ways_next += ways_prev
            ways_prev, ways_curr = ways_curr, ways_next
        return ways_curr
