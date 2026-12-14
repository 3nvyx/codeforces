"""Shared helpers for the offline NeetCode 75 kit.

Solutions import the LeetCode data structures from here:

    from lckit import ListNode, TreeNode, Node

Tests import the loaders, builders and checkers.
"""

import copy
import importlib.util
import os
from collections import deque
from pathlib import Path

import pytest

__all__ = [
    "ListNode", "TreeNode", "Node",
    "load", "build_list", "list_values", "build_tree", "tree_values", "find_node",
    "check", "check_unordered", "check_close", "check_ops", "fail", "run_ops", "fresh",
]


# --------------------------------------------------------------------------- #
# LeetCode data structures
# --------------------------------------------------------------------------- #

class ListNode:
    """Singly linked list node (same shape as LeetCode's)."""

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode({self.val})"


class TreeNode:
    """Binary tree node (same shape as LeetCode's)."""

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self):
        return f"TreeNode({self.val})"


class Node:
    """Graph node used by Clone Graph (same shape as LeetCode's)."""

    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

    def __repr__(self):
        return f"Node({self.val})"


# --------------------------------------------------------------------------- #
# Loading the code under test
# --------------------------------------------------------------------------- #

def load(test_file):
    """Load the module next to `test_file` that the tests should exercise.

    Normally that is `solution.py` (your code). With LC_IMPL=reference it is
    `reference.py`, which is how the reference solutions are verified.
    """
    impl = os.environ.get("LC_IMPL", "solution")
    path = Path(test_file).with_name(f"{impl}.py")
    override = os.environ.get("LC_IMPL_FILE")   # test an arbitrary file (used to vet the tests)
    if override:
        path = Path(override)
    spec = importlib.util.spec_from_file_location(f"lc_{path.parent.name}_{impl}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fresh(value):
    """Deep copy of an input, so a solution that mutates it cannot corrupt the test."""
    return copy.deepcopy(value)


# --------------------------------------------------------------------------- #
# Linked list and tree builders
# --------------------------------------------------------------------------- #

def build_list(values, cycle_pos=-1):
    """[1, 2, 3] -> 1 -> 2 -> 3. `cycle_pos` links the tail back to that index."""
    dummy = tail = ListNode()
    nodes = []
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
        nodes.append(tail)
    if nodes and cycle_pos >= 0:
        tail.next = nodes[cycle_pos]
    return dummy.next


def list_values(head, limit=100_000):
    """1 -> 2 -> 3 -> [1, 2, 3]. Fails cleanly on a cycle or a non-list."""
    out = []
    node = head
    while node is not None:
        if not isinstance(node, ListNode):
            return f"<not a ListNode: {_short(node)}>"
        out.append(node.val)
        if len(out) > limit:
            return f"<linked list has a cycle or more than {limit} nodes>"
        node = node.next
    return out


def build_tree(values):
    """LeetCode level-order list -> tree. [3, 9, 20, None, None, 15, 7]."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def tree_values(root, limit=100_000):
    """Tree -> LeetCode level-order list with trailing Nones trimmed."""
    if root is None:
        return []
    if not isinstance(root, TreeNode):
        return f"<not a TreeNode: {_short(root)}>"
    out = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        if len(out) > limit:
            return f"<tree has a cycle or more than {limit} nodes>"
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def find_node(root, val):
    """First node (BFS order) whose value is `val`, or None."""
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            continue
        if node.val == val:
            return node
        queue.append(node.left)
        queue.append(node.right)
    return None


# --------------------------------------------------------------------------- #
# Checkers: every failure prints the input, the expected value and your output
# --------------------------------------------------------------------------- #

def _short(value, width=300):
    text = repr(value)
    if len(text) > width:
        text = text[: width - 20] + f" ... ({len(text)} chars)"
    return text


def fail(got, expected_text, **inputs):
    """Fail the current test with a clean LeetCode-style message."""
    lines = ["Wrong answer", "Input:"]
    lines += [f"    {name} = {_short(value)}" for name, value in inputs.items()]
    lines += [f"Expected: {expected_text}", f"Got:      {_short(got)}"]
    pytest.fail("\n".join(lines), pytrace=False)


def check(got, expected, **inputs):
    """Exact comparison."""
    if got != expected or (isinstance(expected, bool) != isinstance(got, bool)):
        fail(got, _short(expected), **inputs)


def check_close(got, expected, tol=1e-5, **inputs):
    """Floating point comparison."""
    if not isinstance(got, (int, float)) or isinstance(got, bool) or abs(got - expected) > tol:
        fail(got, _short(expected), **inputs)


def _canon(value, inner):
    items = [sorted(item) if inner else item for item in value]
    return sorted(items)


def check_unordered(got, expected, inner=False, **inputs):
    """The answer may come back in any order.

    inner=True also ignores the order inside each element (3Sum, Group Anagrams).
    """
    note = " (any order)"
    try:
        same = _canon(got, inner) == _canon(expected, inner)
    except TypeError:
        same = False
    if not same:
        fail(got, _short(expected) + note, **inputs)


def run_ops(cls, ops, args):
    """Drive a design class LeetCode-style.

    ops  = ["Trie", "insert", "search"]
    args = [[], ["apple"], ["apple"]]
    Returns the list of results; the constructor's slot is None.
    """
    obj = cls(*args[0])
    out = [None]
    for name, arg in zip(ops[1:], args[1:]):
        out.append(getattr(obj, name)(*arg))
    return out


def check_ops(cls, ops, args, expected, tol=None):
    """Run a design class and report the first operation whose result is wrong."""
    got = run_ops(cls, ops, fresh(args))
    for i, (g, e) in enumerate(zip(got, expected)):
        if tol is not None and isinstance(e, float):
            ok = isinstance(g, (int, float)) and not isinstance(g, bool) and abs(g - e) <= tol
        else:
            ok = g == e and isinstance(g, bool) == isinstance(e, bool)
        if not ok:
            call = f"{ops[i]}({', '.join(_short(a, 80) for a in args[i])})"
            lines = [
                "Wrong answer",
                f"Operations: {_short(ops[: i + 1])}",
                f"Arguments:  {_short(args[: i + 1])}",
                f"Step {i}: {call}",
                f"Expected: {_short(e)}",
                f"Got:      {_short(g)}",
            ]
            pytest.fail("\n".join(lines), pytrace=False)
