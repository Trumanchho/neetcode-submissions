class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        visited = set()
        q = collections.deque()        

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))
        distance = 0
        while q:
            distance += 1
            for i in range(len(q)):
                row, col = q.popleft()
                for dr, dc in directions:
                    nr, nc = row+dr, col+dc
                    if (
                        nr in range(ROWS) and
                        nc in range(COLS) and
                        grid[nr][nc] > 0 and
                        (nr,nc) not in visited
                    ):
                        q.append((nr,nc))
                        visited.add((nr,nc))
                        grid[nr][nc] = distance
            
        print(grid)


"""
Idea: 
Instead of searching through the matrix for 0s and running bfs for each 0,
Run one bfs but add all zeros into the queue first.
This is called multi-source bfs.
"""