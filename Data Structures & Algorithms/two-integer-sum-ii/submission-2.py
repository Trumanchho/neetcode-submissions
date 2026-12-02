class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1
        while l < r:
            if numbers[l] + numbers[r] > target:
                r -= 1
            elif numbers[l] + numbers[r] < target:
                l += 1
            else:
                return [l+1, r+1]
        return []



"""
[1 2 3 3 7]
 l r
0+1 <= sum <= n-1 + n

l,r = 0,n

l+r < sum






"""