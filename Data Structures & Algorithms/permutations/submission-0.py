class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        perm = []
        res = []

        def dfs(nums):
            if not len(nums):
                res.append(perm.copy())
                return

            for i in range(len(nums)):
                perm.append(nums[i])
                nums.pop
                dfs(nums[:i] + nums[i+1:])
                perm.pop()
        dfs(nums)
        return res