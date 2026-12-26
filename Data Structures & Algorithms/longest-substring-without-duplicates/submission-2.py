class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        best = 0
        substring = {}
        while r < len(s):
            if s[r] not in substring:
                substring[s[r]] = r
            else:
                l = max(l, substring[s[r]] + 1)
                substring[s[r]] = r
            r += 1
            best = max(best, r-l)
        return best
"""

zxyzyzx
    l 
      r

{
    z: 5
    x: 1
    y: 4
}
b = 3
"""