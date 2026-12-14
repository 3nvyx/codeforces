from typing import Optional

from lckit import ListNode


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)       # a node before the head, so the head can be removed too
        slow = fast = dummy
        for _ in range(n):              # open a gap of n nodes between the pointers
            fast = fast.next
        while fast.next:                # move both until fast is on the last node
            slow = slow.next
            fast = fast.next
        slow.next = slow.next.next      # slow is just before the node to remove: skip it
        return dummy.next               # not head: head may be the node that was removed
