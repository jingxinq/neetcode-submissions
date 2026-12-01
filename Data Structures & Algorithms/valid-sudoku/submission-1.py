class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        n = len(board)
        for row in board:
            digits = set()
            for i in row:
                if i.isdigit():
                    if not digits:
                        digits.add(i)
                    else:
                        if i in digits:
                            return False
                        else:
                            digits.add(i)
        for j in range(n):
            digits = set()
            for i in range(n):
                digit = board[i][j]
                if digit.isdigit():
                    if not digits:
                        digits.add(digit)
                    else:
                        if digit in digits:
                            return False
                        else:
                            digits.add(digit)

        for row in range(0, 9, 3):
            for col in range(0, 9, 3):
                digits = set()
                for i in range(row, row+3):
                    for j in range(col, col+3):
                        digit = board[i][j]
                        if digit.isdigit():
                            if not digits:
                                digits.add(digit)
                            else:
                                if digit in digits:
                                    return False
                                else:
                                    digits.add(digit)
        return True



            



        
                    

            
        