class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        best = 0
        for num in nums:
            if num - 1 not in num_set: # its a start of a sequence
                count = 1
                while num + count in num_set:
                    count += 1
                best = max(best, count)
        return best





"""
Idea:
create a num_set hash for O(1) lookup
Iteratively go through nums.
If num is the start of a sequence (num -1) is not in num_set:
    count = 1
    then start counting while (num + count) is in num_set
    if count > best: best = count

20 4 2 10 3 4 5 21

2 3 4 5
c = 4
best = 4
"""