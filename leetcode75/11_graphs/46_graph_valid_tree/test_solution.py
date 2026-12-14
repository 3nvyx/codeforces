import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)

# Caterpillar tree on 2000 nodes: a path 0-1-...-1499 with 500 extra leaves hanging off it.
CATERPILLAR = [[i, i + 1] for i in range(1499)] + [[3 * i, 1500 + i] for i in range(500)]

# 2000 nodes, exactly n - 1 = 1999 edges, but not a tree: a path on nodes 0..1498 (1498 edges),
# and a 501-node cycle on nodes 1499..1999 (501 edges). Not connected, and it has a cycle.
RIGHT_COUNT_NOT_TREE = (
    [[i, i + 1] for i in range(1498)]
    + [[i, i + 1] for i in range(1499, 1999)]
    + [[1999, 1499]]
)

# Random tree on 2000 nodes with shuffled labels and shuffled edge order.
_rng = random.Random(46)
_label = list(range(2000))
_rng.shuffle(_label)
RANDOM_TREE = [[_label[_rng.randrange(v)], _label[v]] for v in range(1, 2000)]
_rng.shuffle(RANDOM_TREE)

# Complete graph on 100 nodes: 4950 edges, near the edge limit.
DENSE = [[a, b] for a in range(100) for b in range(a + 1, 100)]

CASES = [
    # (n, edges, expected)
    (5, [[0, 1], [0, 2], [0, 3], [1, 4]], True),
    (5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]], False),      # cycle 1-2-3
    (4, [[0, 1], [2, 3]], False),                               # no cycle, but two pieces
    (1, [], True),                                              # a single node is a tree
    (2, [], False),                                             # two nodes, nothing joins them
    (2, [[0, 1]], True),        # the edge back to where you came from is not a cycle
    (3, [[0, 1], [1, 2], [2, 0]], False),                       # triangle
    (4, [[0, 1], [1, 2], [2, 0]], False),       # n - 1 edges, yet a cycle plus an isolated node
    (6, [[0, 1], [1, 5], [2, 3], [3, 4], [4, 2]], False),       # n - 1 edges; cycle away from node 0
    (4, [[1, 2], [2, 3], [1, 3], [0, 1]], False),               # connected, one edge too many
    (2000, CATERPILLAR, True),                                  # large tree
    (2000, CATERPILLAR[:-1] + [[0, 1499]], False),              # large: leaf dropped, cycle added
    (2000, RIGHT_COUNT_NOT_TREE, False),                        # large: edge count alone is not enough
    (2000, RANDOM_TREE, True),                                  # large random tree
    (100, DENSE, False),                                        # 4950 edges
]


@pytest.mark.parametrize("n, edges, expected", CASES)
def test_graph_valid_tree(n, edges, expected):
    got = mod.Solution().validTree(n, fresh(edges))
    check(got, expected, n=n, edges=edges)
