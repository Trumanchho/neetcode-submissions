class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        comb = []
        res = []
        candidates.sort()
        
        def dfs(i):
            if sum(comb) == target:
                res.append(comb.copy())
                return
            if sum(comb) > target:
                return

            for j in range(i, len(candidates)):
                if j != i and candidates[j] == candidates[j-1]:
                    continue
                # If there are duplicates, ex. 11123,
                # The branch skips all following duplicated numbers.
                
                comb.append(candidates[j])

                dfs(j + 1)
                comb.pop()

        dfs(0)
        return res
        

"""
[10,1,2,7,6,1,5]
[1 1 2 5 6 7 10]


"""