class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # for i in range(len(board)):
        #     row = sorted(board[i])
        #     for j in range(1, len(board)):
        #         if row[j] != '.' and row[j] == row[j - 1]:
        #             return False

        # for j in range(len(board)):
        #     column = []
        #     for i in range(len(board)):
        #         column.append(board[i][j])
        #     sc = sorted(column)
        #     for k in range(1, len(sc)):
        #         if sc[k] != '.' and sc[k] == sc[k - 1]:
        #             return False
        
        # for i in range(len(board)):
        #     start_r = (i // 3) * 3
        #     start_c = (i % 3) * 3
        #     cube = []
        #     for r in range(3):
        #         for c in range(3):
        #             cube.append(board[start_r + r][start_c + c])
        #     cube = sorted(cube)
        #     for k in range(1, len(cube)):
        #         if cube[k] != '.' and cube[k] == cube[k - 1]:
        #             return False
        # return True

        # for row in range(9):
        #     seen = set()
        #     for i in range(9):
        #         if board[row][i] == '.':
        #             continue
        #         if board[row][i] in seen:
        #             return False
        #         seen.add(board[row][i])
        
        # for col in range(9):
        #     seen = set()
        #     for i in range(9):
        #         if board[i][col] == '.':
        #             continue
        #         if board[i][col] in seen:
        #             return False
        #         seen.add(board[i][col])

        # for sqr in range(9):
        #     seen = set()
        #     for i in range(3):
        #         for j in range(3):
        #             row = (sqr // 3) * 3 + i
        #             col = (sqr % 3) * 3 + j
        #             if board[row][col] == '.':
        #                 continue
        #             if board[row][col] in seen:
        #                 return False
        #             seen.add(board[row][col])
        # return True

        row = defaultdict(set)
        col = defaultdict(set)
        sqr = defaultdict(set)

        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue
                if (board[r][c] in row[r] or 
                board[r][c] in col[c] or 
                board[r][c] in sqr[(r//3, c//3)]):
                    return False
                
                row[r].add(board[r][c])
                col[c].add(board[r][c])
                sqr[(r//3, c//3)].add(board[r][c])
        return True


        

            

             
        
        

                
            
