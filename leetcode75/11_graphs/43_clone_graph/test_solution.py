import random
from collections import deque

import pytest
from lckit import Node, fail, load

mod = load(__file__)


def build_graph(adj):
    """Adjacency list (node i+1 -> neighbour values) -> list of Node objects, node 1 first."""
    nodes = [Node(i + 1) for i in range(len(adj))]
    for node, neighbor_vals in zip(nodes, adj):
        node.neighbors = [nodes[v - 1] for v in neighbor_vals]
    return nodes


def inspect_clone(got, originals, adj):
    """Return None if `got` is a correct deep copy, otherwise a description of the problem."""
    if not adj:
        return None if got is None else "<expected None for an empty graph>"
    original_ids = {id(n) for n in originals}
    by_val = {}                         # val -> the one clone object carrying that val
    queue = deque([got])
    seen = set()
    while queue:
        node = queue.popleft()
        if not hasattr(node, "val") or not hasattr(node, "neighbors"):
            return f"<found {node!r} where a Node was expected>"
        if id(node) in seen:
            continue
        seen.add(id(node))
        if id(node) in original_ids:
            return f"<the result contains the ORIGINAL Node({node.val}); every node must be a new object>"
        if node.val in by_val:
            return f"<the copy contains two different Node objects with val {node.val}>"
        by_val[node.val] = node
        if len(seen) > len(adj):
            return f"<the copy has more than {len(adj)} nodes>"
        try:
            queue.extend(node.neighbors)
        except TypeError:
            return f"<Node({node.val}).neighbors is {node.neighbors!r}, expected a list>"
    if got.val != 1:
        return f"<returned the copy of node {got.val}, expected the copy of node 1>"
    shape = []
    for val in range(1, len(adj) + 1):
        if val not in by_val:
            return f"<node {val} is missing from the copy>"
        shape.append([n.val for n in by_val[val].neighbors])
    if [sorted(x) for x in shape] != [sorted(x) for x in adj]:
        return shape
    return None


def cycle(n):
    return [[(i - 1) % n + 1, (i + 1) % n + 1] for i in range(n)]


def path(n):
    return [[v for v in (i, i + 2) if 1 <= v <= n] for i in range(n)]


def complete(n):
    return [[v for v in range(1, n + 1) if v != i + 1] for i in range(n)]


def random_connected(n, extra_edges, seed):
    rng = random.Random(seed)
    edges = set()
    for v in range(2, n + 1):                   # random spanning tree keeps it connected
        edges.add((rng.randint(1, v - 1), v))
    while len(edges) < n - 1 + extra_edges:
        a, b = rng.sample(range(1, n + 1), 2)
        edges.add((min(a, b), max(a, b)))
    adj = [[] for _ in range(n)]
    for a, b in sorted(edges):
        adj[a - 1].append(b)
        adj[b - 1].append(a)
    return adj


CASES = [
    # adjacency list: entry i holds the neighbours of node i + 1
    [[2, 4], [1, 3], [2, 4], [1, 3]],
    [[]],                                        # single node
    [],                                          # empty graph: None in, None out
    [[2], [1]],                                  # two nodes: the smallest cycle of references
    [[2, 3], [1, 3], [1, 2]],                    # triangle
    [[2], [1, 3], [2, 4], [3, 5], [4]],          # path
    [[2, 3, 4, 5], [1], [1], [1], [1]],          # star: node 1 in the middle
    [[2], [1, 3, 4, 5], [2], [2], [2]],          # star whose centre is NOT the given node
    [[2, 3], [1, 4, 5], [1, 6, 7], [2], [2], [3], [3]],   # tree
    complete(6),                                 # dense: every node reached many times
    cycle(100),                                  # largest size, one big loop
    path(100),                                   # largest size, 100 nodes deep
    complete(40),                                # 780 edges
    random_connected(100, 150, seed=43),         # largest size, random shape
]


@pytest.mark.parametrize("adj", CASES)
def test_clone_graph(adj):
    originals = build_graph(adj)
    snapshot = [(n.val, [id(x) for x in n.neighbors]) for n in originals]

    got = mod.Solution().cloneGraph(originals[0] if originals else None)

    wanted = "a deep copy with the same adjacency list as the input"
    if got is None and adj:
        fail(None, wanted, adjList=adj)
    problem = inspect_clone(got, originals, adj)
    if problem is not None:
        fail(problem, wanted, adjList=adj)
    if snapshot != [(n.val, [id(x) for x in n.neighbors]) for n in originals]:
        fail("<the original graph was modified>", "the original graph left untouched", adjList=adj)
