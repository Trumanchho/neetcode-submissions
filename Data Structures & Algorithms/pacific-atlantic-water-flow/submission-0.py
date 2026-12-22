class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        pac, atl =  set(), set()

        def bfs(r,c,ocean):
            visited=set()
            nonlocal pac, atl
            q = collections.deque([(r,c)])
            while q:
                row, col = q.popleft()

                for dr, dc in directions:
                    nr, nc = row+dr, col+dc
                    if ocean == pac:
                        if nc < 0 or nr < 0:
                            return True
                    elif ocean == atl:
                        if nc >= COLS or nr >= ROWS:
                            return True
                    if (
                        nr in range(ROWS) and
                        nc in range(COLS) and
                        heights[nr][nc] <= heights[row][col] and
                        (nr, nc) not in visited
                    ):
                        q.append((nr,nc))
                        visited.add((nr,nc))
    
            return False

        for r in range(ROWS):
            for c in range(COLS):
                if bfs(r, c, pac):
                    pac.add((r, c))
        
        for r in range(ROWS):
            for c in range(COLS):
                if bfs(r,c,atl):
                    atl.add((r,c))

        return [list(node) for node in pac & atl]
