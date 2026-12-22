class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        pac, atl =  set(), set()

        def bfs(r,c,ocean):
            q = collections.deque([(r,c)])
            ocean.add((r,c))
            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    nr, nc = row+dr, col+dc
                    if (
                        nr in range(ROWS) and 
                        nc in range(COLS) and
                        heights[nr][nc] >= heights[row][col] and 
                        (nr, nc) not in ocean
                    ):
                        q.append((nr,nc))
                        ocean.add((nr,nc))

        for r in range(ROWS):
            bfs(r, 0, pac)
            bfs(r, COLS-1, atl)
        
        for c in range(COLS):
            bfs(0,c,pac)
            bfs(ROWS-1,c,atl)

        return [list(node) for node in pac & atl]
"""
IDEA: 
run bfs on the nodes touching the pacific ocean border. add the nodes that the bfs reaches to a pacific set.
Do the same for the nodes touching the atlantic ocean border.
return the intersection of the 2 sets.
"""