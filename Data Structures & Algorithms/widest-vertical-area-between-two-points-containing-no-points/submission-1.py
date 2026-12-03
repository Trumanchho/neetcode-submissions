class Solution:
    def maxWidthOfVerticalArea(self, points: List[List[int]]) -> int:
        best = 0
        sortedPoints = sorted(points, key=lambda x: x[0])
        for i in range(0, len(sortedPoints)-1):
            x1 = sortedPoints[i][0]
            x2 = sortedPoints[i+1][0]
            
            best = max(best, abs(x1-x2))

        return best
            
