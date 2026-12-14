from typing import Optional

from lckit import ListNode


class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None                 # head of the part that is already reversed
        while head:
            nxt = head.next         # save the rest before overwriting the link
            head.next = prev        # flip this node's link backwards
            prev = head
            head = nxt
        return prev                 # the old last node is the new head
