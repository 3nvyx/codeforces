from typing import List

END = "$"      # key that marks "a word ends at this trie node" (never a board letter)


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # 1. Put every word into a trie made of nested dicts.
        trie = {}
        for word in words:
            node = trie
            for ch in word:
                node = node.setdefault(ch, {})
            node[END] = word

        rows, cols = len(board), len(board[0])
        found = []

        # 2. Walk the board and the trie together.
        def explore(r, c, parent):
            ch = board[r][c]
            node = parent[ch]
            word = node.pop(END, None)    # pop: a word is reported once, however many paths spell it
            if word is not None:
                found.append(word)

            board[r][c] = "#"             # mark the cell as used on the current path
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node:
                    explore(nr, nc, node)
            board[r][c] = ch              # un-mark on the way back

            if not node:                  # nothing left below: cut the dead branch off the trie
                del parent[ch]

        for r in range(rows):
            for c in range(cols):
                if board[r][c] in trie:
                    explore(r, c, trie)
        return found
