class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 0
        letters = set()
        max_len = 0
        while r < len(s):
            if s[r] not in letters:
                letters.add(s[r])
                r += 1
            else:
                while s[l] != s[r]:
                    letters.remove(s[l])
                    l += 1
                letters.add(s[r])
                r += 1
                l += 1
            max_len = max(max_len, r-l)
        return max_len

"""
abcabcbb
 l
    r
(abc)
"""