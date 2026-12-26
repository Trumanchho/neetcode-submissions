class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        sub = []
        nums.sort()
        def dfs(i):
            res.append(sub.copy())
            if i == len(nums):
                return

            
            for j in range(i,len(nums)):
                if i != j and nums[j-1] == nums[j]: # skip
                    continue
                sub.append(nums[j])
                dfs(j+1)
                sub.pop()
        dfs(0)
        return res

"""
[1 2 2] 
        
    1   2   2
  2 2  2 
2   
"""