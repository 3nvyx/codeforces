import random

import pytest
from lckit import check, fail, fresh, load

mod = load(__file__)


def _rotated(matrix):
    """Oracle, straight from the definition: the cell that ends up at (r, c) is the one that
    started at (n-1-c, r)."""
    n = len(matrix)
    return [[matrix[n - 1 - c][r] for c in range(n)] for r in range(n)]


def _rows(matrix):
    """Accept rows that became tuples (matrix[:] = zip(...)), as LeetCode does."""
    if isinstance(matrix, list):
        return [list(row) if isinstance(row, tuple) else row for row in matrix]
    return matrix


def _grid(n):
    return [[r * n + c + 1 for c in range(n)] for r in range(n)]


_rng = random.Random(68)
RANDOM_20 = [[_rng.randint(-1000, 1000) for _ in range(20)] for _ in range(20)]

CASES = [
    # (matrix, expected)
    ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[7, 4, 1], [8, 5, 2], [9, 6, 3]]),
    ([[1, 2], [3, 4]], [[3, 1], [4, 2]]),
    ([[5]], [[5]]),                                        # 1x1
    ([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],
     [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]),
    ([[-1, -1], [2, -1]], [[2, -1], [-1, -1]]),            # negatives and repeated values
    ([[0, 1], [0, 0]], [[0, 0], [0, 1]]),                  # clockwise, not counter-clockwise
    ([[1, 2, 3], [0, 0, 0], [0, 0, 0]], [[0, 0, 1], [0, 0, 2], [0, 0, 3]]),   # top row -> right column
    (_grid(5), _rotated(_grid(5))),                        # odd size: the centre cell stays put
    (_grid(6), _rotated(_grid(6))),                        # even size: no centre cell
    (_grid(20), _rotated(_grid(20))),                      # largest allowed size
    (RANDOM_20, _rotated(RANDOM_20)),
]


@pytest.mark.parametrize("matrix, expected", CASES)
def test_rotate_image(matrix, expected):
    work = fresh(matrix)
    returned = mod.Solution().rotate(work)
    result = _rows(work)
    if result != expected and work == matrix and _rows(returned) == expected:
        fail(
            work,
            "the rotation done in place. You returned a correctly rotated copy, but the matrix "
            "you were given is unchanged: assign into matrix[i][j] and return nothing",
            matrix=matrix,
        )
    check(result, expected, matrix=matrix)
