class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        # res = 0
        # l = len(s)-1
        # while s[l] == " " and l >= 0:
        #     l -= 1
        # while s[l] != " " and l >= 0:
        #     l -= 1
        #     res += 1

        # return res
        
        return len(s.strip().split(' ')[-1])