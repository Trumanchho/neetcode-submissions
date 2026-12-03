class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        i = 0
        res = []
        while i < len(nums) - 2:
            if i > 0 and nums[i] == nums[i - 1]:
                i += 1
                continue
            j = i+1
            k = len(nums)-1
            while j<k:
                if nums[j] + nums[k] > -1 * nums[i]:
                    k -= 1
                elif nums[j] + nums[k] < -1 * nums[i]:
                    j += 1
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    j+=1
                    k-=1
                    while nums[j] == nums[j-1] and j<k:
                        j += 1
            i += 1
        return res



"""
i+j+k = 0
i+j = -k
[-1,0,1,2,-1,-4]
[-4,-1,-1,0,1,2]

"""