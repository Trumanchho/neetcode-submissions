class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        max_prev = float('-inf')
        best = float('-inf')
        for num in nums:
            max_prev = max(max_prev + num, num)
            best = max(best, max_prev)
        return best
"""
IDEA: (Kadane's Algorithm)
for each num, we can either
(1) start a new subarray or 
(2) add to the previous subarray
dp[i] = max((1),(2))
and keep track of best: maximum dp[i]
return best

[2 -3 4 -2 2 1 -1 4]
[2 -1 4. 2 4 5  4 8]

"""