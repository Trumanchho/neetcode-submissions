class Solution:
    def canJump(self, nums: List[int]) -> bool:
        reachable = False
        curr = len(nums) - 2
        steps = 1
        if len(nums) == 1:
            return True
        while curr >= 0:
            reachable = steps 
            if nums[curr] >= steps:
                reachable = True
                steps = 1
            else:
                reachable = False
                steps += 1
            curr -= 1
        return reachable


"""
1 2 0 1 0
....l

1 2 1 0 1
    ..l
"""