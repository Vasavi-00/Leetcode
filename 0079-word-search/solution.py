class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        rows = len(board)
        cols = len(board[0])
        visited = [[False]*cols for _ in range(rows)]
        dr = [-1,1,0,0]
        dc = [0,0,-1,1]
        def backtrack(row,col,index):
            if index == len(word):
                return True
            if row<0 or row>=rows or col>=cols or col<0:
                return False
            if visited[row][col] or board[row][col]!=word[index]:
                return False
            visited[row][col] = True
            for i in range(4):
                new_row = dr[i]+row
                new_col = dc[i]+col
                if backtrack(new_row,new_col,index+1):
                    return True
            visited[row][col] = False
            return False
        for r in range(rows):
            for c in range(cols):
                if backtrack(r,c,0):
                    return True
        return False

        
