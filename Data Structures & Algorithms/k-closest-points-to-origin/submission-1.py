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