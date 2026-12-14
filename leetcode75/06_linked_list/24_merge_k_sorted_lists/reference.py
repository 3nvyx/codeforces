import heapq
from typing import List, Optional

from lckit import ListNode


class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # One heap entry per non-empty list: (value, list index, node). The index breaks ties
        # between equal values, so Python never has to compare two ListNode objects.
        heap = [(node.val, i, node) for i, node in enumerate(lists) if node]
        heapq.heapify(heap)

        dummy = tail = ListNode()
        while heap:
            _, i, node = heapq.heappop(heap)        # smallest front node of all lists
            tail.next = node
            tail = node
            if node.next:                           # that list's next node becomes its front
                heapq.heappush(heap, (node.next.val, i, node.next))
        return dummy.next
