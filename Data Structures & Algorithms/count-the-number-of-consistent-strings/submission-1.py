class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        allow_dict = set(allowed)
        print(allow_dict)
        res = 0
        for word in words:
            allow = True
            for c in word:
                if c not in allow_dict:
                    allow = False
                    break
            if allow:
                res += 1
        return res