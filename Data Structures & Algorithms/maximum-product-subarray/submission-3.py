class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_dp = 1
        min_dp = 1
        best = float('-inf')
        for i, num in enumerate(nums):
            tmp = max_dp
            max_dp = max(num, num*tmp, num*min_dp)
            min_dp = min(num, num*tmp, num*min_dp)
            best = max(best, max_dp)
        return best

""" 
IDEA: Consider
-4 -3 -2

max = -4
min = -4
best = -4
   -3 0 -2
[1 -3 0 0]

-1 -2 -3 -4
-1  2 -6 24 
"""