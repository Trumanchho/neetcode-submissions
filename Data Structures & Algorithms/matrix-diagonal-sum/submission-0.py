class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        res = 0
        w = len(mat)
        for i in range(w):
            for j in range(w):
                if i == j or i == w - 1 - j:
                    res += mat[i][j]
        return res