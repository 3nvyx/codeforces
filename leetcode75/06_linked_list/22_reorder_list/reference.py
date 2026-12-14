from typing import Optional

from lckit import ListNode


class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        if not head:
            return

        # 1. Find the middle: slow stops on the last node of the first half.
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # 2. Cut the list in two and reverse the second half.
        second = slow.next
        slow.next = None                    # without this cut the result has a cycle
        prev = None
        while second:
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt

        # 3. Weave: after each node of the first half, insert one from the reversed half.
        first, second = head, prev
        while second:
            first_next, second_next = first.next, second.next   # save before rewiring
            first.next = second
            second.next = first_next
            first, second = first_next, second_next
