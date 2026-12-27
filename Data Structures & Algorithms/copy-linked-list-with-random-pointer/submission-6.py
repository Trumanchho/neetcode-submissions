"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        curr = head
        oldToNew = {}
        oldToNew[None] = None
        
        while curr:
            oldToNew[curr] = Node(curr.val)
            curr = curr.next
        
        curr = head
        while curr:
            oldToNew[curr].next = oldToNew[curr.next]
            oldToNew[curr].random = oldToNew[curr.random]
            curr = curr.next
        return oldToNew[head]

"""
{old1: new1, old2: new2}

map[old1].next = map[old1.next]
map[old1].random = map[old1.random] 
"""