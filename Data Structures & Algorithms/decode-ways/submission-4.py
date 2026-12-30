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
 1 0
[0 0 1]
11 1 1
1 11 1
1 1 11
if 0:
    if [i-1] == 0 or int([i-1] + [i]) > 26
        return 0
    else
        ways -= 1
else:
    if [i-1] == 0 or int([i-1] + [i]) > 26
        continue
    else
        ways += 1

5 4 9 1
1 1 1 1


"""