import pytest
from lckit import build_list, check, list_values, load

mod = load(__file__)

# The maximum size is only 30 nodes, so there is no speed test here: every approach is O(n).
FULL = list(range(1, 31))

CASES = [
    # (values, n, values of the expected list)
    ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
    ([1], 1, []),                              # the only node: result is the empty list
    ([1, 2], 1, [1]),                          # remove the tail
    ([1, 2], 2, [2]),                          # remove the head: needs a dummy or a special case
    ([1, 2, 3], 3, [2, 3]),                    # head again, longer list
    ([1, 2, 3], 2, [1, 3]),
    ([1, 2, 3], 1, [1, 2]),
    ([5, 5, 5, 5], 2, [5, 5, 5]),              # equal values: position decides, not value
    ([0, 100, 0, 100], 4, [100, 0, 100]),
    (FULL, 30, FULL[1:]),                      # n == length: remove the first node
    (FULL, 1, FULL[:-1]),                      # remove the last node
    (FULL, 15, FULL[:15] + FULL[16:]),         # 15th from the end is the value 16
    (FULL, 29, FULL[:1] + FULL[2:]),           # second node
]


@pytest.mark.parametrize("vals, n, expected", CASES)
def test_remove_nth_node_from_end_of_list(vals, n, expected):
    head = build_list(vals)                    # a fresh linked list for every case
    got = mod.Solution().removeNthFromEnd(head, n)
    check(list_values(got), expected, head=vals, n=n)
