class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {")": "(", "]": "[", "}": "{"}      # closer -> the opener it needs
        stack = []                                   # openers still waiting to be closed
        for ch in s:
            if ch in pairs:
                # A closer must match the most recently opened bracket that is still open.
                if not stack or stack.pop() != pairs[ch]:
                    return False
            else:
                stack.append(ch)
        return not stack                             # anything left was never closed
