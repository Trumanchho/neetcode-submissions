class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            res[i] *= prefix
            prefix *= nums[i]
        suffix  = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
        return res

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
