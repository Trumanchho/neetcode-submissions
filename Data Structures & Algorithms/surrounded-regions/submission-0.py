class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        directions = [(1,0), (0,1), (-1,0), (0,-1)]
        edge_regions = set()
        visited = set()

        def bfs(r,c):
            q = collections.deque([(r,c)])
            edge_regions.add((r,c))
            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc
                    if (
                        0 <= nr < ROWS and
                        0 <= nc < COLS and
                        board[nr][nc] == 'O' and
                        (nr, nc) not in edge_regions
                    ):
                        q.append((nr,nc))
                        edge_regions.add((nr,nc))

        for r in range(ROWS):
            if board[r][0] == 'O':
                bfs(r,0)
            if board[r][COLS-1] == 'O':
                bfs(r,COLS-1)
        for c in range(COLS):
            if board[0][c] == 'O':
                bfs(0,c)
            if board[ROWS-1][c] == 'O':
                bfs(ROWS-1,c)

        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O' and (r,c) not in edge_regions:
                    board[r][c] = 'X'