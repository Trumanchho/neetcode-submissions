class Solution:
    def longestPalindrome(self, s: str) -> str:
        resIndex = 0
        reslen = 0
        for i in range(len(s)):
            l,r = i,i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r-l+1) > reslen:
                    reslen = r-l+1
                    resIndex = l
                l -= 1
                r += 1
            l,r = i,i+1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r-l+1) > reslen:
                    reslen = r-l+1
                    resIndex = l
                l -= 1
                r += 1
        return s[resIndex:resIndex + reslen]

"""
IDEA:
Use a 2 pointers approach.
for ith letter in s, expand outward with l and r pointers:
    Two cases:
    1) odd palindrome:
        start l/r at i
    2) even palindrome:
        start l at i, r at i+1
    
    expand outward and if s[l] == s[r] update length of palindrome 
    keep track of resLen and resIndex (starting index of palindrome)
    
    return res[resIndex:resIndex + resLen]

"""