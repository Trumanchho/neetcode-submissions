class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dparr = [amount + 1] * (amount + 1)
        dparr[0] = 0
        for amt in range(1, amount + 1):
            for c in coins:
                i = amt - c
                if i >= 0:
                    dparr[amt] = min(dparr[amt], dparr[i] + 1)
        print(dparr)
        return -1 if dparr[amount] > amount else dparr[amount]
"""
0 1 2 3 4 5 6 7 8 9 10 11 12 
0 1 1 2 2 1 2 2 3 3 2  3  3
1 2 5

0 1 2 3
0 4 1 4
2
"""