import random

import pytest
from lckit import check_unordered, fresh, load

mod = load(__file__)


def traceable(board, word):
    """Independent check for one word: grow every partial path one letter at a time."""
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


def random_case():
    """12x12 board over 8 letters; half the words are read off the board, half are random."""
    rng = random.Random(2120)
    letters = "abcdefgh"
    board = [[rng.choice(letters) for _ in range(12)] for _ in range(12)]
    words = set()
    while len(words) < 150:                       # words traced along a random walk
        r, c = rng.randrange(12), rng.randrange(12)
        path = [(r, c)]
        for _ in range(rng.randint(1, 9)):
            r, c = path[-1]
            steps = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))
                     if 0 <= r + dr < 12 and 0 <= c + dc < 12 and (r + dr, c + dc) not in path]
            if not steps:
                break
            path.append(rng.choice(steps))
        words.add("".join(board[r][c] for r, c in path))
    while len(words) < 300:                       # random strings: most are not on the board
        words.add("".join(rng.choice(letters) for _ in range(rng.randint(2, 7))))
    words = sorted(words)
    rng.shuffle(words)
    return board, words, [w for w in words if traceable(board, w)]


def shared_prefix_case():
    """4,012 words that all start with 'aaaaaa', on a board whose top half is all 'a'.

    Searching the board once per word walks the same thousands of 'a' paths again for every
    single word. A trie walks them once, for all the words together.

    The bottom half is a checkerboard of two letter groups: one colour only holds letters
    from "bcdef", the other only from "ghijk", so two neighbouring cells down there never
    come from the same group. Expected answer by construction:
      - present: six a's straight down a column, then the four letters below them;
      - absent: every other word has its 7th and 8th letter from the same group.
    """
    rng = random.Random(212)
    groups = ("bcdef", "ghijk")
    board = [["a"] * 12 for _ in range(6)]
    for r in range(6, 12):
        board.append([rng.choice(groups[(r + c) % 2]) for c in range(12)])
    present = {"aaaaaa" + "".join(board[r][c] for r in range(6, 10)) for c in range(12)}
    absent = set()
    while len(absent) < 4_000:
        group = rng.choice(groups)
        absent.add("aaaaaa" + rng.choice(group) + rng.choice(group)
                   + rng.choice("bcdefghijk") + rng.choice("bcdefghijk"))
    words = sorted(present | absent)
    rng.shuffle(words)
    return board, words, sorted(present)


def sandwich_case():
    """30,000 words (the limit) shaped 'aaa' + four letters + 'aaa'.

    Rows 0-3 and 8-11 are all 'a'; rows 4-7 are a checkerboard of two letter groups, as in
    shared_prefix_case. Both ends of every word are 'aaa', so searching one word at a time is
    slow from either end, even with the usual tricks (letter counts, searching the reversed
    word). Expected answer by construction:
      - present: straight down a column through rows 1 to 10;
      - absent: the four middle letters contain two neighbours from the same group.
    """
    rng = random.Random(2121)
    letters = "bcdefghijklmno"
    groups = (letters[:7], letters[7:])
    board = [["a"] * 12 for _ in range(4)]
    for r in range(4, 8):
        board.append([rng.choice(groups[(r + c) % 2]) for c in range(12)])
    board += [["a"] * 12 for _ in range(4)]
    present = {"aaa" + "".join(board[r][c] for r in range(4, 8)) + "aaa" for c in range(12)}
    absent = set()
    while len(present) + len(absent) < 30_000:
        middle = [rng.choice(letters) for _ in range(4)]
        i = rng.randrange(3)
        middle[i + 1] = rng.choice(groups[middle[i] in groups[1]])     # same group as middle[i]
        absent.add("aaa" + "".join(middle) + "aaa")
    words = sorted(present | absent)
    rng.shuffle(words)
    return board, words, sorted(present)


CASES = [
    # (board, words, expected in any order)
    ([list("oaan"), list("etae"), list("ihkr"), list("iflv")],
     ["oath", "pea", "eat", "rain"], ["eat", "oath"]),
    ([list("ab"), list("cd")], ["abcb"], []),                    # would need the 'b' twice
    ([["a"]], ["a"], ["a"]),
    ([["a"]], ["b", "aa", "ab"], []),
    ([list("aa")], ["a", "aa", "aaa"], ["a", "aa"]),             # only two cells to use
    # a word that is the start of another word: keep going after finding the short one
    ([list("oath")], ["oa", "oat", "oath", "oaths", "at", "hta", "ota"],
     ["oa", "oat", "oath", "at", "hta"]),
    # "ab" can be traced four different ways: it still appears once
    ([list("ab"), list("ba")], ["ab", "ba", "aba", "bab", "abab", "abba", "aa"],
     ["ab", "ba", "aba", "bab", "abab"]),
    # no diagonal steps, no wrapping around an edge
    ([list("abc"), list("def"), list("ghi")], ["aei", "ca", "adg", "cfi", "beh", "gda", "ifc"],
     ["adg", "cfi", "beh", "gda", "ifc"]),
    # every cell is 'a': the longest path covers the 9 cells once
    ([list("aaa"), list("aaa"), list("aaa")], ["a" * n for n in range(1, 11)],
     ["a" * n for n in range(1, 10)]),
    # cells must be released when a path is abandoned
    ([list("abc"), list("aed"), list("afg")],
     ["abcdefg", "gfedcbaaa", "eaabcdgfa", "befa", "dgc", "ade"],
     ["abcdefg", "befa", "eaabcdgfa", "gfedcbaaa"]),
    # nothing on the board at all
    ([list("xyz"), list("xyz")], ["abc", "def", "a"], []),
    random_case(),
    shared_prefix_case(),
    sandwich_case(),
]


@pytest.mark.parametrize("board, words, expected", CASES)
def test_word_search_ii(board, words, expected):
    got = mod.Solution().findWords(fresh(board), fresh(words))
    check_unordered(got, expected, board=board, words=words)
