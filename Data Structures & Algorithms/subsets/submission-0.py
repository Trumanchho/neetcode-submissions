class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # res = [[]]
        # for num in nums:
        #     # res += [subset + [num] for subset in res]
        #     for subset in res:
        #         res = res + [subset + [num]]
        # return res
        res = []
        subset = []
        def dfs(i):
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            subset.append(nums[i])
            dfs(i + 1)

            subset.pop()
            dfs(i + 1)
        dfs(0)
        return res

        """

        dfs(3) [1,2,3]
        dfs(3) [1,2]
        dfs(3) [1,3]
        dfs(3) [1]
        dfs(3) [2,3]
        dfs(3) [2]
        dfs(3) [3]
        dfs(3) []

        """



