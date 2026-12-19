# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        p1 = l1
        p2 = l2
        carry = False
        res = ListNode()
        prev = res
        while p1 and p2:
            digit_sum = p1.val + p2.val + 1 if carry else p1.val + p2.val
            prev.next = ListNode(digit_sum % 10)
            carry = True if digit_sum >= 10 else False
            p1 = p1.next
            p2 = p2.next
            prev = prev.next

        
        while p1:
            digit_sum = p1.val + 1 if carry else p1.val
            prev.next = ListNode(digit_sum % 10)
            carry = True if digit_sum >= 10 else False
            p1 = p1.next
            prev = prev.next
        while p2:
            digit_sum = p2.val + 1 if carry else p2.val
            prev.next = ListNode(digit_sum % 10)
            carry = True if digit_sum >= 10 else False
            p2 = p2.next
            prev = prev.next
        
        if carry:
            prev.next = ListNode(1)
        return res.next

"""
32
19

51

23
91
"""