class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # previous[j] = LCS length of (the part of text1 processed so far, text2[:j])
        previous = [0] * (len(text2) + 1)
        for ch1 in text1:
            current = [0]                        # LCS with an empty text2 prefix is 0
            for j, ch2 in enumerate(text2):
                if ch1 == ch2:
                    # Match: both characters extend the LCS of the two shorter prefixes.
                    current.append(previous[j] + 1)
                else:
                    # No match: drop one character, from text1 (previous[j + 1])
                    # or from text2 (current[j]), whichever keeps more.
                    up, left = previous[j + 1], current[j]
                    current.append(up if up > left else left)
            previous = current
        return previous[-1]
