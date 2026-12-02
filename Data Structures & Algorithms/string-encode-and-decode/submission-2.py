class Solution:

    def encode(self, strs: List[str]) -> str:
        if len(strs) == 0:
            return "0"
        encoded = ""
        for s in strs:
            encoded = encoded + str(len(s)) + "#" + s
        print(encoded)
        return encoded

    def decode(self, s: str) -> List[str]:
        if s == "":
            return [""]
        if s == "0":
            return []
        l, r = 0, 0
        decoded = []
        while r < len(s):
            if s[r] != "#":
                r += 1
            else:
                length = int(s[l:r])
                l = r + 1
                r = l + length
                word = s[l:r]
                decoded.append(s[l:r])
                l = r
        return decoded

# 5#hello5#World
