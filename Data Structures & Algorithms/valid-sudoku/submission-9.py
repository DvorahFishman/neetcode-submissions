class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        seen = set()
        
        for i, row in enumerate(board):
            for j, num in enumerate(row):
                if num != ".":                
                    row_tag = (i, num)
                    col_tag = (num, j)
                    box_tag = (i // 3, j // 3, num)
                
                    if row_tag in seen or col_tag in seen or box_tag in seen:
                        return False
    
                    seen.update([row_tag, col_tag, box_tag])
                
        return True
