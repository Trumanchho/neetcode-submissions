class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
        directions = [(1,0), (0,1), (-1,0), (0,-1)]




        q = collections.deque()
        for r in range(ROWS):
            for c in range(COLS):
                if (r == 0 or c == 0 or r == ROWS-1 or c == COLS-1) and board[r][c] == 'O':
                    q.append((r,c))
                    board[r][c] = 'T'
        while q:
            row, col = q.popleft()
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if (
                    0 <= nr < ROWS and
                    0 <= nc < COLS and
                    board[nr][nc] == 'O'
                ):
                    q.append((nr,nc))
                    board[nr][nc] = 'T'


        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == 'T':
                    board[r][c] = 'O'