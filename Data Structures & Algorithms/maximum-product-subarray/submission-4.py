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
IDEA: 
Since there can be negative numbers, we should keep track of a min_dp product and a max_dp product.
Consider 3 cases at each number:
(1) start a new subarray: dp[i] = num
(2) multiply to max_dp: dp[i] = num * max_dp[i]
(3) multiply to min_dp: dp[i] = num * min_dp[i]
Then, 
max_dp[i] = max((1),(2),(3)) and
min_dp[i] = min((1),(2),(3))
keep track of a best: best = max(best, max_dp[i])

SPACE OPTIMIZE: since we only need the prev value, we dont need an entire dp array for max_dp and min_dp. Instead,
tmp = max_dp
max_dp = max(num, num*tmp, num*min_dp)
min_dp = min(num, num*tmp, num*min_dp)

**NOTE**: we need to use a tmp variable because max_dp may be updated before calculating min_dp

-4 -3 -2

max = -4
min = -4
best = -4
   -3 0 -2
[1 -3 0 0]

-1 -2 -3 -4
-1  2 -6 24 
"""