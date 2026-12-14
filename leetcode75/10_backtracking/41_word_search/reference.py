from typing import List


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])

        def search(r, c, i):
            """Can word[i:] be traced starting at cell (r, c)?"""
            if board[r][c] != word[i]:
                return False              # also rejects cells marked "#" (already on the path)
            if i == len(word) - 1:
                return True
            board[r][c] = "#"             # mark as used
            found = False
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and search(nr, nc, i + 1):
                    found = True
                    break
            board[r][c] = word[i]         # restore before returning, success or not
            return found

        return any(search(r, c, 0) for r in range(rows) for c in range(cols))
