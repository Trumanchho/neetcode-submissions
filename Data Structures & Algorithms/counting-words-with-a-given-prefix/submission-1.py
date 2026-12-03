class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        pref_len = len(pref)
        count = 0
        for word in words:
            if len(word) < pref_len:
                continue
            if pref == word[0:pref_len]:
                count += 1
        return count