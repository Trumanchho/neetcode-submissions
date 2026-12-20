class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        best = 0
        visited = set()

        def islandSize(r,c):
            q = collections.deque([(r,c)])
            size = 1
            while q:
                row, col = q.popleft()
                for dr, dc in [(0,1), (1,0), (0,-1), (-1,0)]:
                    nr, nc = row + dr, col + dc
                    if (
                        nr in range(ROWS) and 
                        nc in range(COLS) and
                        grid[nr][nc] == 1 and
                        (nr, nc) not in visited
                    ):
                        q.append((nr,nc))
                        visited.add((nr,nc))
                        size += 1
                    visited.add((row,col))
            return size

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1 and (r,c) not in visited:
                    best = max(best, islandSize(r,c))
        
        return best