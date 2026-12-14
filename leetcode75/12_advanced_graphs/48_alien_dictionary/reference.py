from collections import deque
from typing import List


class Solution:
    def alienOrder(self, words: List[str]) -> str:
        # Every letter is a node, including letters that end up with no constraints.
        comes_after = {ch: set() for word in words for ch in word}   # a -> letters after a
        indegree = {ch: 0 for ch in comes_after}

        # Each adjacent pair of words gives at most one rule: their first differing letters.
        for first, second in zip(words, words[1:]):
            for a, b in zip(first, second):
                if a != b:
                    if b not in comes_after[a]:      # do not count the same rule twice
                        comes_after[a].add(b)
                        indegree[b] += 1
                    break                            # later positions tell us nothing
            else:
                # No difference within the shared length: the shorter word must come first.
                if len(first) > len(second):
                    return ""

        # Kahn's topological sort.
        queue = deque(ch for ch in indegree if indegree[ch] == 0)
        order = []
        while queue:
            ch = queue.popleft()
            order.append(ch)
            for nxt in comes_after[ch]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)

        # Letters stuck on a cycle are never output: the rules contradict each other.
        return "".join(order) if len(order) == len(indegree) else ""
