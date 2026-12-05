class Solution:
    def stringMatching(self, words: List[str]) -> List[str]:
        res = []
        words.sort(key=lambda x: len(x))
        for i in range(len(words)):
            for j in range(len(words)):
                if i != j and words[i] in words[j]:
                    res.append(words[i])
                    break
                    

        return res