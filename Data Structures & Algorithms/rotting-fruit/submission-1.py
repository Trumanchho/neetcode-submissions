class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        visited = set()
        q = collections.deque()
        res = 0

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r,c))
                    grid[r][c] = 0
        time = 0
        while q:
            time -= 1
            for i in range(len(q)):
                row, col = q.popleft()
                visited.add((row,col))
                for dr, dc in directions:
                    nr, nc = row+dr, col+dc
                    if (
                        nr in range(ROWS) and
                        nc in range(COLS) and
                        grid[nr][nc] == 1 and
                        (nr,nc) not in visited
                    ):
                        q.append((nr,nc))
                        visited.add((nr,nc))
                        grid[nr][nc] = time
                        res = min(res, time)

        print(grid)
        print(res)
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1

        return -res
Solution().orangesRotting([[0,2]])

        # for r in range(ROWS):
        #     for c in range(COLS):
        #         if grid[r][c] == 2 and (r,c) not in visited:
        #             time_to_rot = 



"""
[
[1,1,0],
[0,1,1],
[0,1,2]
]
[
[-4, -3, 0], 
[0, -2, -1], 
[0, -1, 0]]
"""