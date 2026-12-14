class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1
        while left < right:
            if not s[left].isalnum():          # symbol or space: it does not count, skip it
                left += 1
            elif not s[right].isalnum():
                right -= 1
            elif s[left].lower() != s[right].lower():
                return False                   # a mirrored pair disagrees
            else:
                left += 1
                right -= 1
        return True
