class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        table = collections.defaultdict(list)

        for s in strs:
            letters = [0]*26
            for c in s:
                letters[ord(c)-ord("a")] += 1
            table[tuple(letters)].append(s)
        
        return [v for v in table.values()]
"""

"""