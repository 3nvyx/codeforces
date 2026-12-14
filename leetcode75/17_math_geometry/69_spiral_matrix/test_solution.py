import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)


def _peel(matrix):
    """Independent oracle: take the top row, turn what is left a quarter turn counter-clockwise
    (so its right column becomes the new top row), repeat."""
    rows = [list(row) for row in matrix]
    out = []
    while rows:
        out += rows.pop(0)
        rows = [list(row) for row in zip(*rows)][::-1]
    return out


def _grid(m, n):
    return [[r * n + c + 1 for c in range(n)] for r in range(m)]


_rng = random.Random(69)
RANDOM_10 = [[_rng.randint(-100, 100) for _ in range(10)] for _ in range(10)]

CASES = [
    # (matrix, expected)
    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3, 6, 9, 8, 7, 4, 5]),
    ([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]], [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]),
    ([[7]], [7]),                                                  # 1x1
    ([[1, 2, 3, 4]], [1, 2, 3, 4]),                                # single row: must not walk back
    ([[1], [2], [3]], [1, 2, 3]),                                  # single column: must not walk back up
    ([[1, 2], [3, 4]], [1, 2, 4, 3]),
    ([[1, 2, 3], [4, 5, 6]], [1, 2, 3, 6, 5, 4]),                  # 2x3
    ([[1, 2], [3, 4], [5, 6]], [1, 2, 4, 6, 5, 3]),                # 3x2
    (_grid(3, 5), [1, 2, 3, 4, 5, 10, 15, 14, 13, 12, 11, 6, 7, 8, 9]),          # inner layer is one row
    (_grid(5, 3), [1, 2, 3, 6, 9, 12, 15, 14, 13, 10, 7, 4, 5, 8, 11]),          # inner layer is one column
    (_grid(4, 4), [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]),
    ([[-1, -1], [-1, 5]], [-1, -1, 5, -1]),                        # negatives and repeated values
    (_grid(7, 10), _peel(_grid(7, 10))),                           # wide, odd number of rows
    (_grid(10, 7), _peel(_grid(10, 7))),                           # tall, odd number of columns
    (RANDOM_10, _peel(RANDOM_10)),                                 # largest allowed size
]


@pytest.mark.parametrize("matrix, expected", CASES)
def test_spiral_matrix(matrix, expected):
    got = mod.Solution().spiralOrder(fresh(matrix))
    check(got, expected, matrix=matrix)
