class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = [1] * len(nums)
        suf = [1] * len(nums)
        for i in range(1, len(nums)):
            pre[i] = pre[i-1] * nums[i-1]
        for i in range(len(nums)-2, -1, -1):
            suf[i] = suf[i+1] * nums[i+1]
        
        for i in range(len(nums)):
            pre[i] = pre[i]*suf[i]
            
        return pre

"""
1
2
4
6

[1 1 2 8]
[48 24 6 1]
[1     1   1*2 1*2*3]
[4*3*2 4*3 4   1    ]
"""
