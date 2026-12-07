# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next = head
        p, c = dummy, dummy.next
        while c is not None:
            if c.val == val:
                p.next = c.next
                c = c.next
            else:
                p = p.next
                c = c.next
        return dummy.next