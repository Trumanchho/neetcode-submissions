class Solution:
    def largestGoodInteger(self, num: str) -> str:
        curr, streak, best = 0, 0, -1
        res = ""
        for i in range(len(num)):
            if num[i] == num[curr]:
                streak += 1
            else:
                streak = 1
                curr = i
            if streak == 3:
                n = int(num[curr])
                if n > best:
                    best = n
                    res = num[curr]*3
                curr = i + 1
                streak = 1
            
        return res

                