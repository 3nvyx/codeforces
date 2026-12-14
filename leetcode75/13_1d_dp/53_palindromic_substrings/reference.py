class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        count = 0
        # 2n - 1 centres: n on a character (odd length), n - 1 between two characters (even).
        for center in range(2 * n - 1):
            left = center // 2
            right = left + center % 2
            # Every successful step outwards is one more palindrome with this centre.
            while left >= 0 and right < n and s[left] == s[right]:
                count += 1
                left -= 1
                right += 1
        return count
