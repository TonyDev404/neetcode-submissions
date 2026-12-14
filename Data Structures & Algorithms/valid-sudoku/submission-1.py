class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in board:
            valid_rows = set()
            for element in row:
                if element == ".":
                    continue
                if element in valid_rows:
                    return False
                valid_rows.add(element)

        for column in range(9):
            valid_columns = set()
            for row in range(9):
                if board[row][column] == ".":
                    continue
                if board[row][column] in valid_columns:
                    return False
                valid_columns.add(board[row][column])

        cajas = {}
        for row in range(9):
            for col in range(9):
                key = (row // 3, col // 3)
                num = board[row][col]
                if num == ".":
                    continue
                if key not in cajas:
                    cajas[key] = set()
                if num in cajas[key]:
                    return False
                cajas[key].add(num)
        return True