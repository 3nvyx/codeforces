import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)


def traceable(board, word):
    """Independent answer for the random cases: grow every partial path one letter at a time."""
    rows, cols = len(board), len(board[0])
    paths = {((r, c),) for r in range(rows) for c in range(cols) if board[r][c] == word[0]}
    for ch in word[1:]:
        longer = set()
        for path in paths:
            r, c = path[-1]
            for cell in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (0 <= cell[0] < rows and 0 <= cell[1] < cols
                        and board[cell[0]][cell[1]] == ch and cell not in path):
                    longer.add(path + (cell,))
        paths = longer
    return bool(paths)


def random_cases(seed, count, letters):
    """6x6 boards over two or three letters with 15-letter words: lots of partial matches."""
    rng = random.Random(seed)
    cases = []
    for i in range(count):
        board = [[rng.choice(letters) for _ in range(6)] for _ in range(6)]
        if i % 2 == 0:                            # a word read off a random walk on the board
            while True:
                path = [(rng.randrange(6), rng.randrange(6))]
                while len(path) < 15:
                    r, c = path[-1]
                    steps = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
                             if 0 <= r + dr < 6 and 0 <= c + dc < 6 and (r + dr, c + dc) not in path]
                    if not steps:
                        break
                    path.append(rng.choice(steps))
                if len(path) == 15:
                    break
            word = "".join(board[r][c] for r, c in path)
        else:                                     # a random word: usually not there
            word = "".join(rng.choice(letters) for _ in range(15))
        cases.append((board, word, traceable(board, word)))
    return cases


CLASSIC = [list("ABCE"), list("SFCS"), list("ADEE")]
TWISTY = [list("ABCE"), list("SFES"), list("ADEE")]
SNAKE = [list("abcdef"), list("lkjihg"), list("mnopqr"), list("xwvuts"), list("yzABCD"),
         list("JIHGFE")]                          # 36 different letters, winding row by row
ALL_A_4 = [list("AAAA") for _ in range(4)]
ALL_A_6 = [list("AAAAAA") for _ in range(6)]

CASES = [
    # (board, word, expected)
    (CLASSIC, "ABCCED", True),
    (CLASSIC, "SEE", True),
    (CLASSIC, "ABCB", False),                     # would need the 'B' twice
    ([["a"]], "a", True),
    ([["a"]], "b", False),
    ([["a"]], "aa", False),                       # longer than the board has cells
    ([list("ab")], "aba", False),                 # may not step back onto a used cell
    ([list("ab"), list("cd")], "ad", False),      # no diagonal steps
    ([list("abc")], "ca", False),                 # no wrapping around the edge
    ([list("aB")], "ab", False),                  # upper and lower case are different letters
    ([list("ab"), list("cd")], "acdb", True),     # down, right, up
    ([list("CAA"), list("AAA"), list("BCD")], "AAB", True),   # cells must be released after a dead end
    (TWISTY, "ABCESEEEFS", True),                 # the first 'E' tried leads nowhere
    (TWISTY, "ABCEFSADEESE", True),               # uses all 12 cells
    (TWISTY, "ABCEFSADEESEA", False),
    (SNAKE, "abcdefghijklmno", True),             # 15 letters, the longest allowed word
    (SNAKE, "abcdefghijklmnx", False),            # wrong only at the very last letter
    (ALL_A_4, "AAAAAAAAAAAAAAB", False),          # every path of 14 A's has to be ruled out
    (ALL_A_6, "AAAAAAAAAB", False),
    (ALL_A_4, "AAAAAAAAAAAAAAA", True),
    *random_cases(seed=79, count=6, letters="ABC"),
    *random_cases(seed=790, count=6, letters="AB"),
]


@pytest.mark.parametrize("board, word, expected", CASES)
def test_word_search(board, word, expected):
    got = mod.Solution().exist(fresh(board), word)
    check(got, expected, board=board, word=word)
