class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []
        heapq.heapify(maxHeap)
        for p in points:
            x, y = p[0], p[1]
            dist = -math.sqrt(x**2 + y**2)
            if len(maxHeap) < k:
                heapq.heappush(maxHeap, (dist, [x,y]))
            else:
                heapq.heappushpop(maxHeap, (dist, [x,y]))
        
        return [dist_point[1] for dist_point in list(maxHeap)]

             



"""
3
2
"""