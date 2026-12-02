from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        l,r = 0,0
        count = defaultdict(int)
        best = 0
        while r < len(s):
            count[s[r]] += 1
            while (r-l+1) - max(count.values()) > k:
                count[s[l]] -= 1
                l += 1
            best = max(best, r-l+1)
            r += 1
        return best
            

        


"""
max_so_far = 7
max(counts) = 4
while window_size - max_so_far > k
AAABACCCCCC
l
     r
"""

