import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        res = []
        for point in points:
            if len(distances) < k:
                heapq.heappush(distances, ((-(point[0]**2 + point[1]**2)), point))
            else:
                heapq.heappushpop(distances,(-(point[0]**2 + point[1]**2), point))

        return [d[1] for d in distances]

"""
Trick instead of using min heap to store all points,
Use max heap to store k points with closest distances.

If a new closer point appears,
    the largest (farthest) in the heap will be popped if len(heap) = k 
"""