import pytest
from lckit import check, load

mod = load(__file__)

CASES = [
    # (m, n, expected)
    (3, 7, 28),
    (3, 2, 3),
    (1, 1, 1),                  # already at the goal: one (empty) path
    (1, 100, 1),                # single row
    (100, 1, 1),                # single column
    (2, 2, 2),
    (7, 3, 28),                 # same as (3, 7): rows and columns are interchangeable
    (3, 3, 6),
    (2, 100, 100),              # one "down" placed among 99 "right" moves
    (10, 10, 48_620),
    (100, 5, 4_421_275),        # tall, narrow grid
    # From here on plain recursion needs about as many calls as there are paths.
    (16, 16, 155_117_520),
    (19, 13, 86_493_225),
    (17, 18, 1_166_803_110),
    (51, 9, 1_916_797_311),     # near the 2 * 10^9 limit
]


@pytest.mark.parametrize("m, n, expected", CASES)
def test_unique_paths(m, n, expected):
    got = mod.Solution().uniquePaths(m, n)
    check(got, expected, m=m, n=n)
