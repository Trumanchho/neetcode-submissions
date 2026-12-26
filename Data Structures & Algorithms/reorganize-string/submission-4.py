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

