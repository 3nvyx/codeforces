import pytest
from lckit import check, fresh, load

mod = load(__file__)

# Chain 0 <- 1 <- 2 <- ... : course i needs course i - 1.
CHAIN = [[i, i - 1] for i in range(1, 1500)]

# Ladder: 1000 levels of 2 courses; both courses of a level need both courses of the level
# below. No cycle, but 2^999 different prerequisite paths lead to the bottom. A DFS that only
# remembers the current path (and not the courses it already proved safe) never finishes.
LADDER = []
for _level in range(1, 1000):
    for _a in (2 * _level, 2 * _level + 1):
        for _b in (2 * _level - 2, 2 * _level - 1):
            LADDER.append([_a, _b])

CASES = [
    # (numCourses, prerequisites, expected)
    (2, [[1, 0]], True),
    (2, [[1, 0], [0, 1]], False),
    (4, [[1, 0], [2, 0], [3, 1], [3, 2]], True),        # diamond: reached twice, still no cycle
    (4, [[1, 0], [3, 2], [2, 3]], False),               # the cycle is not reachable from course 0
    (1, [], True),
    (5, [], True),                                      # no prerequisites at all
    (1, [[0, 0]], False),                               # a course that needs itself
    (3, [[0, 1], [1, 2], [2, 0]], False),               # cycle of three
    (5, [[1, 0], [2, 1], [3, 2], [1, 3]], False),       # tail 0 -> 1 leading into a cycle 1-2-3
    (5, [[1, 4], [2, 4], [3, 1], [3, 2]], True),        # the starting course has the highest label
    (3, [[1, 0], [2, 0], [2, 1]], True),                # shortcut edge next to a longer route
    (1500, CHAIN, True),                                # large: long chain
    (1500, CHAIN + [[0, 1499]], False),                 # large: the chain closed into one big cycle
    (2000, LADDER, True),                               # large: exponential number of paths
    (2000, LADDER + [[0, 1999]], False),                # large: same, with one edge closing a cycle
]


@pytest.mark.parametrize("numCourses, prerequisites, expected", CASES)
def test_course_schedule(numCourses, prerequisites, expected):
    got = mod.Solution().canFinish(numCourses, fresh(prerequisites))
    check(got, expected, numCourses=numCourses, prerequisites=prerequisites)
