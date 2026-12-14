class TrieNode:
    __slots__ = ("children", "is_word")

    def __init__(self):
        self.children = {}        # letter -> TrieNode
        self.is_word = False      # True if an inserted word ends exactly here


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_word = True

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and node.is_word      # the path must END a word

    def startsWith(self, prefix: str) -> bool:
        return self._walk(prefix) is not None         # the path only has to exist

    def _walk(self, text: str):
        """Follow `text` letter by letter; return the node reached, or None if the path breaks."""
        node = self.root
        for ch in text:
            node = node.children.get(ch)
            if node is None:
                return None
        return node
