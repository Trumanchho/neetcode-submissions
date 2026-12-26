class Solution:
    def reorganizeString(self, s: str) -> str:
        count = collections.Counter(s)
        max_heap = [(-c, l) for l, c in count.items()]
        heapq.heapify(max_heap)
        print(max_heap)

        res = ""
        pos = 0
        q = collections.deque()
        while max_heap or q:
            pos += 1

            if q and q[0][1] == pos:
                heapq.heappush(max_heap, q.popleft()[0])
                
            if max_heap:
                c, l = heapq.heappop(max_heap)
                if len(res) and res[-1] == l:
                    return ""
                res += l
                if c+1:
                    q.append(((c+1, l), pos+2))
            
            
            
        return res

