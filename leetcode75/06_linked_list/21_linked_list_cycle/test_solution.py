import pytest
from lckit import build_list, check, load

mod = load(__file__)

# The maximum size: 10,000 nodes. Remembering visited nodes in a Python *list* (instead of a
# set) makes every membership test a scan, about 50 million node comparisons in total here.
BIG = list(range(10_000))

CASES = [
    # (values, pos, expected)   pos = index the tail links back to, -1 for no cycle
    ([3, 2, 0, -4], 1, True),
    ([1, 2], 0, True),
    ([1], -1, False),
    ([], -1, False),                   # empty list: head is None
    ([1], 0, True),                    # a single node pointing at itself
    ([1, 2], -1, False),
    ([1, 2], 1, True),                 # the tail points at itself
    ([1, 1, 1, 1], -1, False),         # equal VALUES are not a cycle: compare nodes, not values
    ([1, 2, 3, 4, 5], -1, False),      # odd length, no cycle: fast pointer must not crash
    ([1, 2, 3, 4, 5, 6], -1, False),   # even length, no cycle
    ([1, 2, 3, 4, 5], 2, True),
    (BIG, -1, False),
    (BIG, 0, True),                    # one big loop through every node
    (BIG, 9_999, True),                # long straight part, then a one-node loop at the very end
    (BIG, 5_000, True),
]


@pytest.mark.parametrize("vals, pos, expected", CASES)
def test_linked_list_cycle(vals, pos, expected):
    head = build_list(vals, cycle_pos=pos)     # a fresh linked list for every case
    got = mod.Solution().hasCycle(head)
    check(got, expected, head=vals, pos=pos)
