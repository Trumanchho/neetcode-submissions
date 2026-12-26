class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        ROWS, COLS= len(grid), len(grid[0])
        res = [r.copy() for r in grid]
        for r in range(ROWS):
            for c in range(COLS):
                pos = r * COLS + c
                new_pos = (pos + k) % (ROWS*COLS)
                nr = new_pos // COLS
                nc = new_pos % COLS
                res[nr][nc] = grid[r][c]
        return res
