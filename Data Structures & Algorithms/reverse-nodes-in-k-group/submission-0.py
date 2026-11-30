class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        dummy = ListNode(0)
        dummy.next = head

        prevGroupTail = dummy

        while True:

            slow = prevGroupTail.next
            fast = slow

            # Check whether k nodes are available
            for i in range(k):
                if fast is None:
                    return dummy.next
                fast = fast.next

            # Preserve the connection to the next group
            groupTail = slow

            # Reverse current group
            prev = fast
            curr = slow

            while curr != fast:
                nextNode = curr.next
                curr.next = prev
                prev = curr
                curr = nextNode

            # Connect previous group to reversed group
            prevGroupTail.next = prev

            # Update tail for the next iteration
            prevGroupTail = groupTail