# Time Complexity: O(n^2)
# Space Complexity: O(n^2)
# Approach: BFS
class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        
        def numToCoord(num):
            row = (num-1) // n
            rem = (num-1) % n
            
            if row % 2 == 1:
                rem = n-rem-1
            row = n-row-1
            return (row, rem)
        
        q = deque([(1, 0)])
        visited = {1}
        while len(q) != 0:
            tile, steps = q.popleft()
            for i in range(1, 7):
                _tile = tile+i
                if _tile > n*n:
                    break
                r, c = numToCoord(_tile)
                if board[r][c] != -1:
                    _tile = board[r][c]
                if _tile == n*n:
                    return steps+1
                if _tile not in visited:
                    q.append((_tile, steps+1))
                    visited.add(_tile)
        return -1
