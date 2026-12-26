class Solution:
    def reorganizeString(self, s: str) -> str:
        count = collections.Counter(s)
        max_heap = [(-c, l) for l, c in count.items()]
        heapq.heapify(max_heap)
        print(max_heap)

        res = ""
        prev = None
        while max_heap:

            c, l = heapq.heappop(max_heap)
            res += l
            
            if prev:
                heapq.heappush(max_heap, prev)
            
            if c+1:
                prev = (c+1, l)
            else:
                prev = None
            
        return res if not prev else ""

"""
IDEA: 
Store letters in a priority queue with their frequency as the priority.
while PQ:
If prev variable holds something, push it to PQ
pop, append popped letter to res and decrement the frequency. However, DONT push back into PQ because we have to wait one letter. Store it in prev variable instead.

if prev still holds something after PQ is empty, that means there a letter must be beside itself so return ""
"""

