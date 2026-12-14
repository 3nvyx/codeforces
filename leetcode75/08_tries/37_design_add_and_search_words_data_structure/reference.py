class TrieNode:
    __slots__ = ("children", "is_word")

    def __init__(self):
        self.children = {}        # letter -> TrieNode
        self.is_word = False      # True if an added word ends exactly here


class WordDictionary:
    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_word = True

    def search(self, word: str) -> bool:
        def match(node, i):
            """Can word[i:] be matched starting from `node`?"""
            if i == len(word):
                return node.is_word
            ch = word[i]
            if ch == ".":
                # wildcard: any child may stand in for this position
                return any(match(child, i + 1) for child in node.children.values())
            child = node.children.get(ch)
            return child is not None and match(child, i + 1)

        return match(self.root, 0)
