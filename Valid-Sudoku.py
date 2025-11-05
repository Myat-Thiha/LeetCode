def check_row(r, board):
    seen = set()
    for ch in board[r]:
        if ch != '.':
            if ch in seen: return False
            seen.add(ch)
    return True

def check_col(c, board):
    seen = set()
    for i in range(9):
        ch = board[i][c]
        if ch != '.':
            if ch in seen: return False
            seen.add(ch)
    return True

def check_square(r, c, board):
    seen = set()
    for i in range(3):
        for j in range(3):
            ch = board[r+i][c+j]
            if ch != '.':
                if ch in seen: return False
                seen.add(ch)
    return True

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = 9
        for i in range(n):
            if not check_row(i, board) or not check_col(i, board):
                return False
        for r in range(0, n, 3):
            for c in range(0, n, 3):
                if not check_square(r, c, board):
                    return False
        return True
