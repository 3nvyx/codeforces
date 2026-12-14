import random

import pytest
from lckit import check, fresh, load

mod = load(__file__)

# 2000 nodes: a path through nodes 0..1499, the other 500 nodes are isolated.
PATH_PLUS_ISOLATED = [[i, i + 1] for i in range(1499)]

# 2000 nodes paired up: 1000 components of size 2.
PAIRS = [[2 * i, 2 * i + 1] for i in range(1000)]

# 2000 nodes with scrambled labels: 100 cliques of 10 nodes (45 edges each, 4500 edges in
# total) and 1000 isolated nodes. Edge order is shuffled as well.
_rng = random.Random(47)
_label = list(range(2000))
_rng.shuffle(_label)
CLIQUES = [
    [_label[10 * k + i], _label[10 * k + j]]
    for k in range(100) for i in range(10) for j in range(i + 1, 10)
]
_rng.shuffle(CLIQUES)

# One big cycle through 1500 nodes.
RING = [[i, (i + 1) % 1500] for i in range(1500)]

CASES = [
    # (n, edges, expected)
    (5, [[0, 1], [1, 2], [3, 4]], 2),
    (5, [[0, 1], [1, 2], [2, 3], [3, 4]], 1),
    (4, [[0, 1]], 3),                           # nodes without edges are components too
    (1, [], 1),
    (4, [], 4),
    (6, [[0, 1], [2, 3], [4, 5]], 3),
    (3, [[0, 1], [1, 2], [2, 0]], 1),           # cycle: "n - len(edges)" would say 0
    (4, [[0, 1], [1, 2], [2, 0]], 2),           # cycle + isolated node
    (4, [[0, 1], [2, 3], [0, 2]], 1),           # third edge joins two groups: union the ROOTS
    (6, [[5, 4], [4, 3], [0, 5]], 3),           # {0, 3, 4, 5}, {1}, {2}; component not at node 0's side
    (7, [[0, 1], [1, 2], [3, 4], [4, 5], [5, 3], [2, 0]], 3),   # two triangles + node 6
    (2000, PATH_PLUS_ISOLATED, 501),            # large
    (2000, PAIRS, 1000),                        # large
    (2000, CLIQUES, 1100),                      # large, 4500 edges
    (1500, RING, 1),                            # large
]


@pytest.mark.parametrize("n, edges, expected", CASES)
def test_number_of_connected_components_in_an_undirected_graph(n, edges, expected):
    got = mod.Solution().countComponents(n, fresh(edges))
    check(got, expected, n=n, edges=edges)
