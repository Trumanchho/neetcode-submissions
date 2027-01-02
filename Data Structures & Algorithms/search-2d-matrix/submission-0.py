class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l, r = 0, len(matrix[0]) - 1
        t, b = 0, len(matrix) - 1
        while l<=r and t<=b:
            mid_row = (b - t) // 2 + t
            mid_col = (r - l) // 2 + l
            if target < matrix[mid_row][0]:
                b = mid_row - 1
            elif target > matrix[mid_row][-1]:
                t = mid_row + 1
            else:
                if target < matrix[mid_row][mid_col]:
                    r = mid_col - 1
                elif target > matrix[mid_row][mid_col]:
                    l = mid_col + 1
                else:
                    return True
        return False