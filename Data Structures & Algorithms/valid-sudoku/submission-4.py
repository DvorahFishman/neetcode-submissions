class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool: 
        rows = [{} for _ in range(9)]
        cols = [{} for _ in range(9)]
        dice = [{} for _ in range(9)]



        for i, row in enumerate(board):
            for j, num in enumerate(row):
                if num in rows[i] or num in cols[j] or num in dice[(i // 3) * 3 + (j // 3)]:
                    return False
                if num != ".":
                    rows[i][num] = 1
                    cols[j][num] = 1
                    dice[(i // 3) * 3 + (j // 3)][num] = 1            
        return True

        