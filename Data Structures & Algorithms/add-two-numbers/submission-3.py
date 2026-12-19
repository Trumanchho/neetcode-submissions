# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        carry = False
        res = ListNode()
        prev = res
        while l1 or l2 or carry:
            d1 = l1.val if l1 else 0
            d2 = l2.val if l2 else 0

            d_sum = d1 + d2 + 1 if carry else d1 + d2
            prev.next = ListNode(d_sum % 10)
            carry = True if d_sum >= 10 else False
            
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
            prev = prev.next

        return res.next

"""
32
19

51

23
91
"""