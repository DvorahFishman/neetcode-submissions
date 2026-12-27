class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        box, col = [0] *9, [0] *9
        for i in range(9):
            row = 0
            for j in range(9):
                if board[i][j] == ".":
                    continue
                num = ord(board[i][j]) - ord('1')
                mask = 1<<num
                idx = (i//3)*3 + (j//3)
                if (row&mask) or (col[j]&mask) or (box[idx]&mask):
                    return False
                row |= mask
                col[j] |= mask
                box[idx] |= mask
        return True
        