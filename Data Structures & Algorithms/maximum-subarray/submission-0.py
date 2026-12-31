class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_prev = float('-inf')
        best = float('-inf')
        for num in nums:
            max_prev = max(max_prev + num, num)
            best = max(best, max_prev)
        return best
"""       
[2 -3 4 -2 2 1 -1 4]
[2 -1 4. 2 4 5  4 8]
[2 -1]

[2 -1 3  1 3 4. 3 7]
"""