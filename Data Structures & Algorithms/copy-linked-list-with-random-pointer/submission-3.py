from collections import defaultdict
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
        
        # TWO-PASS SOLUTION
        # oldToNew = {}

        # c = head
        # while c:
        #     new = Node(c.val)
        #     oldToNew[c] = new
        #     c = c.next
        
        # c = head

        # while c:
        #     oldToNew[c].next = oldToNew[c.next] if c.next else None
        #     oldToNew[c].random = oldToNew[c.random] if c.random else None
        #     c = c.next
        
        # return oldToNew[head] if head else None

        # ONE-PASS SOLUTION
        oldToNew = defaultdict(lambda: Node(0)) 
        # ^ dict with default Node with value 0
        oldToNew[None] = None
        # map None to None to avoid KeyError
        c = head
        while c:
            oldToNew[c].val = c.val
            oldToNew[c].next = oldToNew[c.next]
            oldToNew[c].random = oldToNew[c.random]
            c = c.next
        
        return oldToNew[head]


"""
Idea:
Keep a map of old nodes to their new replicated node
{old_node: new_node}

Then use the map to assign the new nodes' next and random
"""