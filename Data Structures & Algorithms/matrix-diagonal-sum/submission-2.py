class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        res = 0
        w = len(mat)
        for i in range(w):
            res += mat[i][i]
            res += mat[i][w - 1 -i]

        if w % 2 == 1:
            res -= mat[w//2][w//2]
        return res