import pytest
from lckit import check, fresh, load

mod = load(__file__)


def grid_of(*rows):
    """grid_of("110", "001") -> [["1","1","0"], ["0","0","1"]]"""
    return [list(row) for row in rows]


# One island shaped like a snake: full rows joined alternately at the right and left end.
# 40 x 40 keeps a recursive DFS around 800 calls deep.
SNAKE = []
for _r in range(40):
    if _r % 2 == 0:
        SNAKE.append(["1"] * 40)
    elif _r % 4 == 1:
        SNAKE.append(["0"] * 39 + ["1"])
    else:
        SNAKE.append(["1"] + ["0"] * 39)

# 300 x 300 checkerboard: no two land cells touch, so every land cell is its own island.
CHECKER = [["1" if (r + c) % 2 == 0 else "0" for c in range(300)] for r in range(300)]

# 300 x 300 with every other row all land: 150 islands, each a 300-cell strip.
STRIPES = [["1" if r % 2 == 0 else "0"] * 300 for r in range(300)]

# 300 x 300 covered by 2 x 2 land blocks with one line of water between them.
BLOCKS = [["1" if r % 3 != 2 and c % 3 != 2 else "0" for c in range(300)] for r in range(300)]

CASES = [
    # (grid, expected)
    (grid_of("11110", "11010", "11000", "00000"), 1),
    (grid_of("11000", "11000", "00100", "00011"), 3),
    (grid_of("10", "01"), 2),                       # diagonal contact does not connect
    (grid_of("1"), 1),
    (grid_of("0"), 0),
    (grid_of("000", "000", "000"), 0),              # no land at all
    (grid_of("101101"), 3),                         # single row
    (grid_of("1", "1", "0", "1"), 2),               # single column
    (grid_of("101", "101", "111"), 1),              # U shape: must also walk up, not only down/right
    (grid_of("11111", "10001", "10101", "10001", "11111"), 2),   # ring with an island inside
    ([["1"] * 30 for _ in range(30)], 1),           # solid 30 x 30 block
    (SNAKE, 1),
    (CHECKER, 45_000),      # large: a `visited` list (O(n) lookups) is far too slow here
    (STRIPES, 150),         # large
    (BLOCKS, 10_000),       # large
]


@pytest.mark.parametrize("grid, expected", CASES)
def test_number_of_islands(grid, expected):
    got = mod.Solution().numIslands(fresh(grid))
    check(got, expected, grid=grid)
