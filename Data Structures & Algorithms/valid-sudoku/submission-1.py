class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            row = sorted(board[i])
            for j in range(1, len(board)):
                if row[j] != '.' and row[j] == row[j - 1]:
                    return False

        for j in range(len(board)):
            column = []
            for i in range(len(board)):
                column.append(board[i][j])
            sc = sorted(column)
            for k in range(1, len(sc)):
                if sc[k] != '.' and sc[k] == sc[k - 1]:
                    return False
        
        for i in range(len(board)):
            start_r = (i // 3) * 3
            start_c = (i % 3) * 3
            cube = []
            for r in range(3):
                for c in range(3):
                    cube.append(board[start_r + r][start_c + c])
            cube = sorted(cube)
            for k in range(1, len(cube)):
                if cube[k] != '.' and cube[k] == cube[k - 1]:
                    return False
        return True
            

            

             
        
        

                
            
