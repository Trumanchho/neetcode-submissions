class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        shortest = min([len(s) for s in strs])
        res = ""
        for i in range(shortest):
            l = strs[0][i]
            for s in strs:
                if s[i] != l:
                    return res
            res += l
        return res
                