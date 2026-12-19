class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        for i in range(9):
            drow = dict()
            dcolumn = dict()
            dbox = dict()
            for j in range(9):
                if board[i][j] != ".":
                    if board[i][j] not in drow:
                        drow[board[i][j]] = 1
                    else:
                        return False
                if board[j][i] != ".":
                    if board[j][i] not in dcolumn:
                        dcolumn[board[j][i]] = 1
                    else:
                        return False
            # if i == 0: sx = 0, sy = 0
            # if i == 1: sx = 3, sy = 0
            # if i == 2: sx = 6, sy = 0
            # if i == 3: sx = 0, sy = 3
            # if i == 4: sx = 3, sy = 3
            # if i == 5: sx = 6, sy = 3
            # if i == 6: sx = 0, sy = 6
            # if i == 7: sx = 3, sy = 6
            # if i == 8: sx = 6, sy = 6
            for x in range(3):
                sx = (i % 3) * 3
                for y in range(3):
                    sy  = (i // 3) * 3
                    if board[x + sx][y + sy] != ".":
                        if board[x + sx][y + sy] not in dbox:
                            dbox[board[x + sx][y + sy]] = 1
                        else:
                            return False
        return True

            
    
            
        
                