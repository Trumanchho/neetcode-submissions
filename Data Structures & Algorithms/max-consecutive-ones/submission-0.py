class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        prev = 0
        best = 0
        for num in nums:
            if num == 1:
                prev += 1
                best = max(best, prev)
            else:
                prev = 0
        return best