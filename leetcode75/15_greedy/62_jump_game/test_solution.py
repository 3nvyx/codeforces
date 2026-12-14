import pytest
from lckit import check, fresh, load

mod = load(__file__)

N = 100_000
# Index i holds N-2-i, so every jump tops out on index N-2, which holds 0. The last index is
# just out of reach. Backtracking is exponential here and an O(n^2) DP does ~5 billion steps.
LARGE_TRAP = list(range(N - 2, -1, -1)) + [0]
# Same shape, one step longer: every index reaches the last one exactly. Still quadratic for a
# DP that scans all the jumps of every index.
LARGE_JUST_REACHES = list(range(N - 1, -1, -1))

CASES = [
    # (nums, expected)
    ([2, 3, 1, 1, 4], True),
    ([3, 2, 1, 0, 4], False),
    ([0], True),                     # single element: already there
    ([0, 1], False),                 # stuck on the first index
    ([1, 0], True),                  # a zero on the last index does not matter
    ([2, 0, 0], True),               # zero that can be jumped over
    ([3, 0, 0, 0], True),            # one jump clears several zeros and lands exactly on the end
    ([1, 0, 1], False),              # zero that cannot be jumped over
    ([2, 5, 0, 0], True),            # the best move is the short jump, not the longest one
    ([0, 2, 0], False),              # index 1 could reach the end but is itself unreachable
    ([1, 0, 5, 0], False),           # same trap: a big jump that sits behind a gap
    ([5, 4, 3, 2, 1, 0, 0], False),  # everything funnels into the zero at index 5
    ([1] * N, True),                 # large: one step at a time
    (LARGE_TRAP, False),
    (LARGE_JUST_REACHES, True),
]


@pytest.mark.parametrize("nums, expected", CASES)
def test_jump_game(nums, expected):
    got = mod.Solution().canJump(fresh(nums))
    check(got, expected, nums=nums)
