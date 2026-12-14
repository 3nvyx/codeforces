import random

import pytest
from lckit import check, fail, fresh, load

mod = load(__file__)


def _zeroed(matrix):
    """Oracle: build the answer as a new grid from the original zero positions."""
    zero_rows = {r for r, row in enumerate(matrix) if 0 in row}
    zero_cols = {c for row in matrix for c, value in enumerate(row) if value == 0}
    return [
        [0 if r in zero_rows or c in zero_cols else value for c, value in enumerate(row)]
        for r, row in enumerate(matrix)
    ]


def _rows(matrix):
    """Accept rows that became tuples, as LeetCode does."""
    if isinstance(matrix, list):
        return [list(row) if isinstance(row, tuple) else row for row in matrix]
    return matrix


_rng = random.Random(70)

# 200 x 200 (the largest size), non-zero values everywhere except 12 scattered zeros
LARGE_SPARSE = [[_rng.randint(1, 10**9) for _ in range(200)] for _ in range(200)]
for _ in range(12):
    LARGE_SPARSE[_rng.randrange(200)][_rng.randrange(200)] = 0

# 40 x 60 with negatives and a zero in roughly one cell out of 80
MEDIUM_RANDOM = [[_rng.choice([0] + [-3, -2, -1, 1, 2, 3] * 13) for _ in range(60)] for _ in range(40)]

INT_MAX, INT_MIN = 2**31 - 1, -(2**31)

CASES = [
    # (matrix, expected)
    ([[1, 1, 1], [1, 0, 1], [1, 1, 1]], [[1, 0, 1], [0, 0, 0], [1, 0, 1]]),
    ([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]], [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]),   # non-square
    ([[1, 2], [3, 4]], [[1, 2], [3, 4]]),                          # no zeros: unchanged
    ([[0]], [[0]]),                                                # 1x1
    ([[1, 0, 3, 4]], [[0, 0, 0, 0]]),                              # single row
    ([[1], [0], [3]], [[0], [0], [0]]),                            # single column
    # the next five are aimed at the O(1)-space trick of using the first row/column as markers
    ([[1, 0, 3], [4, 5, 6], [7, 8, 9]], [[0, 0, 0], [4, 0, 6], [7, 0, 9]]),   # zero in first row only: column 0 must survive
    ([[1, 2, 3], [0, 5, 6], [7, 8, 9]], [[0, 2, 3], [0, 0, 0], [0, 8, 9]]),   # zero in first column only: row 0 must survive
    ([[0, 2, 3], [4, 5, 6], [7, 8, 9]], [[0, 0, 0], [0, 5, 6], [0, 8, 9]]),   # zero in the corner
    ([[1, 2, 3], [4, 5, 6], [7, 8, 0]], [[1, 2, 0], [4, 5, 0], [0, 0, 0]]),   # inner zero: its markers must not clear row 0 / column 0
    ([[1, 0, 3], [0, 5, 6], [7, 8, 9]], [[0, 0, 0], [0, 0, 0], [0, 0, 9]]),   # first row and first column each have their own zero
    # zeroing as you scan makes new zeros spread ("cascade") until everything is 0
    ([[1, 2, 3, 4], [5, 0, 7, 8], [9, 10, 11, 12], [13, 14, 15, 0]],
     [[1, 0, 3, 0], [0, 0, 0, 0], [9, 0, 11, 0], [0, 0, 0, 0]]),
    # -1 and the 32-bit extremes are ordinary values, not markers
    ([[-1, INT_MAX, 3], [4, 0, INT_MIN], [-1, 8, 9]], [[-1, 0, 3], [0, 0, 0], [-1, 0, 9]]),
    (MEDIUM_RANDOM, _zeroed(MEDIUM_RANDOM)),
    (LARGE_SPARSE, _zeroed(LARGE_SPARSE)),
]


@pytest.mark.parametrize("matrix, expected", CASES)
def test_set_matrix_zeroes(matrix, expected):
    work = fresh(matrix)
    returned = mod.Solution().setZeroes(work)
    result = _rows(work)
    if result != expected and work == matrix and _rows(returned) == expected:
        fail(
            work,
            "the zeroes set in place. You returned a correct new grid, but the matrix you were "
            "given is unchanged: assign into matrix[r][c] and return nothing",
            matrix=matrix,
        )
    check(result, expected, matrix=matrix)
