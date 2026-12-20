class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        ROWS, COLS = len(grid), len(grid[0])
        islands = 0
        visited = set()

        def bfs(r,c):
            q = collections.deque([(r,c)])
            while q:
                row, col = q.popleft() # <- BFS, for DFS, change to pop() instead of popleft() 
                for dr,dc in [(1,0), (0,-1), (-1,0), (0,1)]:
                    nr, nc = row + dr, col + dc
                    if (
                        nr in range(ROWS) and
                        nc in range(COLS) and
                        grid[nr][nc] == "1" and
                        (nr,nc) not in visited
                    ):
                        q.append((nr, nc))
                        visited.add((nr, nc))
                visited.add((row,col))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visited:
                    bfs(r,c)
                    islands += 1
        
        return islands
                

