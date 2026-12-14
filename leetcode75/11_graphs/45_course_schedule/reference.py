from collections import deque
from typing import List


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Kahn's algorithm: repeatedly take a course that has nothing left to wait for.
        unlocks = [[] for _ in range(numCourses)]   # unlocks[b] = courses that need b
        waiting_on = [0] * numCourses               # how many prerequisites are still open
        for course, prereq in prerequisites:
            unlocks[prereq].append(course)
            waiting_on[course] += 1

        ready = deque(c for c in range(numCourses) if waiting_on[c] == 0)
        taken = 0
        while ready:
            done = ready.popleft()
            taken += 1
            for course in unlocks[done]:
                waiting_on[course] -= 1
                if waiting_on[course] == 0:
                    ready.append(course)

        # Courses on a cycle never reach 0 open prerequisites, so they are never taken.
        return taken == numCourses
