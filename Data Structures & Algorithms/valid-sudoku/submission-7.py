class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        dice = defaultdict(set)

        for i, row in enumerate(board):
            for j, num in enumerate(row):
                if num != ".":
                    if num in rows[i] or num in cols[j] or num in dice[(i // 3, j // 3)]:
                        return False
                    
                    rows[i].add(num)
                    cols[j].add(num)
                    dice[(i // 3, j // 3)].add(num)
                
        return True
        