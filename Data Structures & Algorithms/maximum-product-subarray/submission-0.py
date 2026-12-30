class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_dp = [1] + [0] * len(nums)
        min_dp = [1] + [0] * len(nums)
        best = float('-inf')
        for i, num in enumerate(nums):
            max_dp[i+1] = max(num, num*max_dp[i], num*min_dp[i])
            min_dp[i+1] = min(num, num*max_dp[i], num*min_dp[i])
            best = max(best, max_dp[i+1])
        return best

""" 
IDEA: Consider
 2 4 -3  5  -1
[2 8 -3  5 120]
[2 4 -24 -120 -5]
best = 0
   -3 0 -2
[1 -3 0 0]

-1 -2 -3 -4
-1  2 -6 24 
"""