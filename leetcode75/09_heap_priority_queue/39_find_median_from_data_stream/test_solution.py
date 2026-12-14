import bisect
import random

import pytest
from lckit import check_ops, load

mod = load(__file__)


def script(stream, medians):
    """stream: numbers to add, with "?" wherever findMedian is called; medians: its answers."""
    medians = iter(medians)
    ops, args, expected = ["MedianFinder"], [[]], [None]
    for item in stream:
        if item == "?":
            ops.append("findMedian")
            args.append([])
            expected.append(float(next(medians)))
        else:
            ops.append("addNum")
            args.append([item])
            expected.append(None)
    return ops, args, expected


def median_after_each(nums):
    """Independent answers for the big cases: keep a sorted list with bisect.insort."""
    ordered, medians = [], []
    for x in nums:
        bisect.insort(ordered, x)
        n = len(ordered)
        medians.append((ordered[(n - 1) // 2] + ordered[n // 2]) / 2)
    return medians


rng = random.Random(295)
HALF = 25_000                                   # 25,000 addNum + 25,000 findMedian = the limit

# Big case 1: a median query after every single add.
NUMS = [rng.randint(-100_000, 100_000) for _ in range(HALF)]
INTERLEAVED = script([x for n in NUMS for x in (n, "?")], median_after_each(NUMS))

# Big case 2: few distinct values (many ties), again a query after every add.
TIES = [rng.randint(-3, 3) for _ in range(HALF)]
INTERLEAVED_TIES = script([x for n in TIES for x in (n, "?")], median_after_each(TIES))

# Big case 3: all the adds first, then 25,000 queries on the full stream.
ADDS_THEN_QUERIES = script(NUMS + ["?"] * HALF, [median_after_each(NUMS)[-1]] * HALF)

CASES = [
    script([1, 2, "?", 3, "?"], [1.5, 2.0]),
    script([5, "?"], [5.0]),
    script([1, 2, "?"], [1.5]),                              # integer division would give 1
    script([-1, -2, "?"], [-1.5]),                           # floor division would give -2
    script([-1, "?", -2, "?", -3, "?", -4, "?", -5, "?"], [-1.0, -1.5, -2.0, -2.5, -3.0]),
    script([1, "?", 2, "?", 3, "?", 4, "?", 5, "?", 6, "?"], [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]),
    script([6, "?", 5, "?", 4, "?", 3, "?", 2, "?", 1, "?"], [6.0, 5.5, 5.0, 4.5, 4.0, 3.5]),
    script([5, 5, "?", 5, "?", 5, "?"], [5.0, 5.0, 5.0]),    # duplicates are separate elements
    script([1, 3, "?", "?", "?", 2, "?", "?"], [2.0, 2.0, 2.0, 2.0, 2.0]),  # asking must not change anything
    script([10, 1, "?", 9, "?", 2, "?", 8, "?", 3, "?"], [5.5, 9.0, 5.5, 8.0, 5.5]),
    script([-100_000, 100_000, "?", 100_000, "?", 100_000, "?"], [0.0, 100_000.0, 100_000.0]),
    script([0, 0, "?", -100_000, "?", -100_000, "?"], [0.0, 0.0, -50_000.0]),
    INTERLEAVED,
    INTERLEAVED_TIES,
    # The official limits are too small to make "sort the whole list on every call" take 2s,
    # so this one case gets a tighter limit. Two heaps finish it in a few hundredths of a second.
    pytest.param(*ADDS_THEN_QUERIES, marks=pytest.mark.time_limit(0.5)),
]


@pytest.mark.parametrize("ops, args, expected", CASES)
def test_find_median_from_data_stream(ops, args, expected):
    check_ops(mod.MedianFinder, ops, args, expected, tol=1e-5)
