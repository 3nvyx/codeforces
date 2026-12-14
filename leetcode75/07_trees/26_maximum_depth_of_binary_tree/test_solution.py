import pytest
from lckit import build_tree, check, load

mod = load(__file__)

N = 1500
LEFT_CHAIN = [0] + [x for _ in range(N - 1) for x in (0, None)]     # depth N, only left children
RIGHT_CHAIN = [0] + [x for _ in range(N - 1) for x in (None, 0)]    # depth N, only right children
COMPLETE = [i % 201 - 100 for i in range(10_000)]                   # 10,000 nodes, every level full
                                                                    # except the last

CASES = [
    # (tree as a level-order list, expected depth)
    ([3, 9, 20, None, None, 15, 7], 3),
    ([1, None, 2], 2),
    ([], 0),
    ([1], 1),
    ([1, 2, 3], 2),                                   # counting nodes instead of levels gives 3
    ([1, 2, 3, 4, None, None, None, 5], 4),           # deep on the left only: min() gives 2
    ([1, 2, 3, None, None, None, 4, None, 5], 4),     # deep on the right only
    ([1, 2, 3, 4, 5, 6, 7, None, None, None, None, None, None, None, 8], 4),
    ([0, -100, 100, None, -100], 3),                  # node values never matter
    (LEFT_CHAIN, N),
    (RIGHT_CHAIN, N),
    (COMPLETE, (10_000).bit_length()),                # 2^13 <= 10,000 < 2^14, so 14 levels
]


@pytest.mark.parametrize("values, expected", CASES)
def test_maximum_depth_of_binary_tree(values, expected):
    got = mod.Solution().maxDepth(build_tree(values))
    check(got, expected, root=values)
