class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        sp = 0
        if not s:
            return True
        for i in range(len(t)):
            if s[sp] == t[i]:
                sp += 1
            if sp >= len(s):
                return True
        return False