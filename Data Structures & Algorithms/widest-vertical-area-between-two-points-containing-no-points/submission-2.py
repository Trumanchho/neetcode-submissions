class Solution:
    def maxWidthOfVerticalArea(self, points: List[List[int]]) -> int:
        best = 0
        points.sort(key=lambda x: x[0])
        for i in range(0, len(points)-1):
            x1 = points[i][0]
            x2 = points[i+1][0]
            
            best = max(best, abs(x1-x2))

        return best
            
