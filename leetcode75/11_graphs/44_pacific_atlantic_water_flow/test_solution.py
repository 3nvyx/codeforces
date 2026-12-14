import pytest
from lckit import check_unordered, fresh, load

mod = load(__file__)


def all_cells(rows, cols):
    return [[r, c] for r in range(rows) for c in range(cols)]


N = 200

# Height r + c: water only ever moves up or left, so everything reaches the Pacific, but only
# cells already on the bottom or right edge touch the Atlantic. Searching outward from every
# single cell explores a rectangle of up to 40,000 cells each time and is far too slow.
SLOPE = [[r + c for c in range(N)] for r in range(N)]
SLOPE_ANSWER = [[N - 1, c] for c in range(N)] + [[r, N - 1] for r in range(N - 1)]

# A ridge along the main diagonal: above it water runs up/right (top edge = Pacific, right edge
# = Atlantic), below it water runs down/left (bottom = Atlantic, left = Pacific). Every cell works.
RIDGE = [[N - abs(r - c) for c in range(N)] for r in range(N)]

CASES = [
    # (heights, expected cells in any order)
    (
        [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]],
        [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]],
    ),
    ([[1]], [[0, 0]]),
    ([[2, 1], [1, 2]], all_cells(2, 2)),
    ([[1, 2, 3]], all_cells(1, 3)),                 # single row touches top and bottom edges
    ([[3], [2], [1]], all_cells(3, 1)),             # single column
    ([[5, 5, 5], [5, 5, 5], [5, 5, 5]], all_cells(3, 3)),   # equal heights count as "can flow"
    (
        [[1, 1, 1], [1, 0, 1], [1, 1, 1]],          # pit in the middle cannot flow uphill
        [[0, 0], [0, 1], [0, 2], [1, 0], [1, 2], [2, 0], [2, 1], [2, 2]],
    ),
    (
        [[1, 2, 1], [2, 3, 2], [1, 2, 1]],          # peak: two low corners reach one ocean only
        [[0, 1], [0, 2], [1, 0], [1, 1], [1, 2], [2, 0], [2, 1]],
    ),
    ([[0, 100_000], [100_000, 0]], [[0, 1], [1, 0]]),       # extreme heights
    (
        # Winding wall of 9s: the route to an ocean bends in every direction, so a single
        # top-left-to-bottom-right sweep (plain DP over the grid) gets it wrong.
        [[9, 9, 9, 9, 9], [9, 1, 1, 1, 9], [9, 1, 9, 1, 9], [9, 1, 9, 9, 9], [9, 1, 1, 1, 1]],
        [[0, 0], [0, 1], [0, 2], [0, 3], [0, 4], [1, 0], [1, 4], [2, 0], [2, 2], [2, 4],
         [3, 0], [3, 2], [3, 3], [3, 4], [4, 0]],
    ),
    (
        [[3, 2, 4, 1], [1, 5, 1, 3], [5, 1, 5, 2], [1, 1, 4, 4]],   # also breaks a single sweep
        [[0, 2], [0, 3], [1, 1], [1, 3], [2, 0], [2, 1], [2, 2], [3, 0], [3, 1], [3, 2], [3, 3]],
    ),
    ([[7] * 30 for _ in range(30)], all_cells(30, 30)),     # plateau, 900 cells
    (SLOPE, SLOPE_ANSWER),                                  # large: per-cell search times out
    (RIDGE, all_cells(N, N)),                               # large: 40,000 cells in the answer
]


def as_lists(got):
    """Accept (r, c) tuples as well as [r, c] lists."""
    try:
        return [list(cell) for cell in got]
    except TypeError:
        return got


@pytest.mark.parametrize("heights, expected", CASES)
def test_pacific_atlantic_water_flow(heights, expected):
    got = mod.Solution().pacificAtlantic(fresh(heights))
    check_unordered(as_lists(got), expected, heights=heights)
