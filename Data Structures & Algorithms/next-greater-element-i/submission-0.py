
class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        hmap = {}
        stack = []
        res = [-1]*len(nums1)
        for i, num in enumerate(nums1):
            hmap[num] = i
        for num in nums2:
            while len(stack) > 0 and num > stack[-1]:
                res[hmap[stack.pop()]] = num
            if num in hmap:
                stack.append(num)
        return res
        



"""
[4,1,2]
[4]

[-1, 3, -1]
"""