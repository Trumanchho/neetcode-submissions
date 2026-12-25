class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        best = 0

        if len(prices) < 2:
            return 0

        while r < len(prices):
            if prices[r] <= prices[l]:
                l = r
                r += 1
            else:
                best = max(best, prices[r]-prices[l])
                r += 1
        return best


"""
[7,1,5,3,6,4,0,10]
              l r
10 8 7 5 2
"""