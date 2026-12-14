import pytest
from lckit import check_unordered, fresh, load

mod = load(__file__)


def combos(candidates, target):
    """Independent answers for the bigger cases, built coin by coin with a table (no recursion).

    ways[t] holds every combination adding up to t, each as a tuple in non-decreasing order.
    """
    ways = [set() for _ in range(target + 1)]
    ways[0].add(())
    for c in sorted(candidates):
        for t in range(c, target + 1):
            ways[t] |= {w + (c,) for w in ways[t - c]}
    return [list(w) for w in ways[target]]


CASES = [
    # (candidates, target, expected in any order)
    ([2, 3, 6, 7], 7, [[2, 2, 3], [7]]),
    ([2, 3, 5], 8, [[2, 2, 2, 2], [2, 3, 3], [3, 5]]),
    ([2], 1, []),                                 # target smaller than every candidate
    ([3], 9, [[3, 3, 3]]),                        # one number used several times
    ([5, 10], 3, []),
    ([2, 4], 7, []),                              # only even numbers, odd target
    ([8, 7, 4, 3], 11, [[8, 3], [7, 4], [4, 4, 3]]),   # candidates are not sorted
    ([3, 5, 8], 11, [[3, 3, 5], [3, 8]]),         # [3,3,5], [3,5,3], [5,3,3] count once
    ([40], 40, [[40]]),
    ([2], 40, [[2] * 20]),                        # the longest possible combination
    ([7, 3, 2], 18, combos([7, 3, 2], 18)),
    (list(range(11, 41)), 40, combos(list(range(11, 41)), 40)),   # 30 candidates
    ([2, 3, 5], 40, combos([2, 3, 5], 40)),
    # 145 combinations, but over 9 million ordered sequences: generating every ordering and
    # removing the repeats afterwards is too slow here.
    ([5, 4, 3, 2], 40, combos([5, 4, 3, 2], 40)),
]


@pytest.mark.parametrize("candidates, target, expected", CASES)
def test_combination_sum(candidates, target, expected):
    got = mod.Solution().combinationSum(fresh(candidates), target)
    check_unordered(got, expected, inner=True, candidates=candidates, target=target)
