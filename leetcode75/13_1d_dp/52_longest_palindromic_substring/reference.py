class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        best_start, best_len = 0, 1          # any single character is a palindrome

        def expand(left: int, right: int) -> None:
            """Grow outwards while the two ends match; record the widest window reached."""
            nonlocal best_start, best_len
            while left >= 0 and right < n and s[left] == s[right]:
                left -= 1
                right += 1
            # The loop overshoots by one on each side: the palindrome is s[left+1 : right].
            if right - left - 1 > best_len:
                best_start, best_len = left + 1, right - left - 1

        for center in range(n):
            expand(center, center)           # odd length: centre is one character
            expand(center, center + 1)       # even length: centre is between two characters
        return s[best_start:best_start + best_len]
