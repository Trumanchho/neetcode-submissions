class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        comb = []
        res = []
        def dfs(i):
            if sum(comb) == target:
                res.append(comb.copy())
                return
            if sum(comb) > target:
                return

            for i in range(i, len(nums)):
                comb.append(nums[i])
                dfs(i)
                comb.pop()
        dfs(0)
        return res

"""
Idea:
Traverse a decision tree where each node has len(nums)-1-i children.
The children are nums[i], nums[i+1], ..., nums[len(nums)-1]
ex: [2,5,6,9]
start with 0:
                                0
                2          5           6           9
            2  5  6  9   5  6  9     6  9     
        2569 5   6  
stop branching sum of branch >= target
if sum of branch == target, append to res

"""