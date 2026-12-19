# Time Complexity: O(nm)
# Space Complexity: O(1)
# Approach: Matrix
# Note: bad question, relies on the fact that the matrix is of ints and not bools, not truly in-place
class Solution:
    def decodeWasAlive(self, i, j):
        return self.board[i][j] % 2

    def decodeWillBeAlive(self, i, j):
        return 1 if self.board[i][j] >= 2 else 0

    def isCellAlive(self, i, j):
        alive = 0
        if i-1 >= 0: alive += self.decodeWasAlive(i-1, j)
        if i+1 < self.n: alive += self.decodeWasAlive(i+1, j)
        if j-1 >= 0: alive += self.decodeWasAlive(i, j-1)
        if j+1 < self.m: alive += self.decodeWasAlive(i, j+1)
        if i-1 >= 0 and j-1 >= 0: alive += self.decodeWasAlive(i-1, j-1)
        if i+1 < self.n and j-1 >= 0: alive += self.decodeWasAlive(i+1, j-1)
        if i-1 >= 0 and j+1 < self.m: alive += self.decodeWasAlive(i-1, j+1)
        if i+1 < self.n and j+1 < self.m: alive += self.decodeWasAlive(i+1, j+1)
        if self.decodeWasAlive(i, j) == 1:
            return 1 if 2 <= alive <= 3 else 0
        else:
            return 1 if alive == 3 else 0

    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        self.board = board
        self.n = len(board)
        if self.n == 0: return
        self.m = len(board[0])
        if self.m == 0: return
        # We will store extra information in the cells, will the cell be alive?
        # DD = 0, AD = 1, DA = 2, AA = 3
        for r, row in enumerate(board):
            for c, cell in enumerate(row):
                self.board[r][c] += 2 * self.isCellAlive(r, c)
        
        for r, row in enumerate(board):
            for c, cell in enumerate(row):
                self.board[r][c] = self.decodeWillBeAlive(r, c)

