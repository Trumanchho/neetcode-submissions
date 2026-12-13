from collections import defaultdict
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        def charDict(s):
            dic = defaultdict(int)
            for char in s:
                dic[char] += 1
            return dic

        if len(s1) > len(s2):
            return False
        
        s1_dic = charDict(s1)
        
        l,r = 0, len(s1)
        while r <= len(s2):
            s2_dic = charDict(s2[l:r])
            if s2_dic == s1_dic:
                return True
            r += 1
            l += 1
        return False
            
