from typing import Optional

from lckit import ListNode


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        slow = fast = head
        while fast and fast.next:           # fast moves two steps, so both must exist
            slow = slow.next
            fast = fast.next.next
            if slow is fast:                # same node object: fast has lapped slow
                return True
        return False                        # fast ran off the end: the list is finite
