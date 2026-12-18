class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l,r = 0, len(heights) - 1
        best = (r - l) * min(heights[r],heights[l])
        while l < r:
            if heights[l] < heights[r]:
                l += 1
                best = max(best, (r - l) * min(heights[r],heights[l]))
            else:
                r -= 1
                best = max(best, (r - l) * min(heights[r],heights[l]))
        
        return best

"""
We want to maximize width and height of the container
start at the ends for max width. (l and r)

move the smaller of l or r to try and find a higher end

"""