class Solution:
    def numDecodings(self, s: str) -> int:
        dp = [0] * (len(s) + 1)
        dp[-1] = 1
        for i in range(len(s)-1, -1,-1):
            if s[i] == '0':
                continue
            if i + 1 < len(s):
                dp[i] += dp[i+1]
                if int(s[i:i+2]) <= 26:
                    dp[i] += dp[i+2]
            else:
                dp[i] = 1
        return dp[0]
"""
IDEA: build a bottom up DP starting from end of s. This will catch strings starting with '0'
initial dp as [0] * len(s) + [1]
recurrence relation: 
    dp[i] = dp[i+1] + dp[i+2] if s[i] != 0 else 0
                        ^ if s[i:i+2] <= 26
ex. 
1234
at i == 0
the first number can be 1 or 12. So we want:

All the ways to decode when 1 is the first number, which is # ways 234
PLUS
All the ways to decode when 12 is the first number, which is # ways 34



 
 1 0
[0 0 1]
11 1 1
1 11 1
1 1 11

"""