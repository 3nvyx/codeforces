import pytest
from lckit import build_list, check, list_values, load

mod = load(__file__)


def _reordered(vals):
    """Expected order, worked out on a plain Python list with an index at each end."""
    out = []
    i, j = 0, len(vals) - 1
    while i <= j:
        out.append(vals[i])
        if i != j:
            out.append(vals[j])
        i += 1
        j -= 1
    return out


# The maximum size. "Walk to the last node, move it forward, repeat" is O(n^2): hundreds of
# millions of steps here.
BIG_EVEN = [i % 1000 + 1 for i in range(50_000)]
BIG_ODD = [i % 997 + 1 for i in range(49_999)]

CASES = [
    # (values before, values after)
    ([1, 2, 3, 4], [1, 4, 2, 3]),
    ([1, 2, 3, 4, 5], [1, 5, 2, 4, 3]),
    ([1], [1]),
    ([1, 2], [1, 2]),
    ([1, 2, 3], [1, 3, 2]),                        # smallest list that actually changes
    ([1, 2, 3, 4, 5, 6], [1, 6, 2, 5, 3, 4]),
    ([1, 2, 3, 4, 5, 6, 7], [1, 7, 2, 6, 3, 5, 4]),
    ([7, 7, 7, 7], [7, 7, 7, 7]),
    ([5, 4, 3, 2, 1], [5, 1, 4, 2, 3]),            # not sorted: positions matter, not values
    ([1000, 1, 1000, 1], [1000, 1, 1, 1000]),
    (BIG_EVEN, _reordered(BIG_EVEN)),
    (BIG_ODD, _reordered(BIG_ODD)),
]


@pytest.mark.parametrize("vals, expected", CASES)
def test_reorder_list(vals, expected):
    head = build_list(vals)                    # a fresh linked list for every case
    mod.Solution().reorderList(head)           # works in place; the return value is ignored
    # A forgotten "cut" between the two halves leaves a cycle; list_values reports that.
    check(list_values(head), expected, head=vals)
