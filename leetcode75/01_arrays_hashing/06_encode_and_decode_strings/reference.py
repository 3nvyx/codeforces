from typing import List


class Codec:
    def encode(self, strs: List[str]) -> str:
        # Each string becomes  <length>#<characters>.  Example: ["neet", "c#de"] -> "4#neet4#c#de"
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = s.index("#", i)            # first '#' after i ends the length field...
            length = int(s[i:j])           # ...because a length is digits only
            start = j + 1
            result.append(s[start:start + length])   # take exactly `length` characters, whatever they are
            i = start + length             # jump to the next length field
        return result
