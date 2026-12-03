class Solution:
    def arraySign(self, nums: List[int]) -> int:
        indicator = 1
        for num in nums:
            if num < 0:
                indicator *= -1
            if num == 0:
                return 0

        return indicator
