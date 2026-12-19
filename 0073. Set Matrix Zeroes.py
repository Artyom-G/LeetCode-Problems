# Time Complexity: O(nm)
# Space Complexity: O(1)
# Approach: Matrix
class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        first_row = 0 in matrix[0]
        first_col = any(row[0] == 0 for row in matrix)

        # Use first row/column as markers for the entire row/column
        for r, row in enumerate(matrix):
            for c, cell in enumerate(row):
                if cell == 0:
                    matrix[r][0] = float("inf")
                    matrix[0][c] = float("inf")

        for r, row in enumerate(matrix):
            if matrix[r][0] == float("inf") and r != 0:
                for c, cell in enumerate(row):
                    matrix[r][c] = 0

        for c in range(1, len(matrix[0])): 
            if matrix[0][c] == float("inf"):
                for r in range(len(matrix)):
                    matrix[r][c] = 0

        # Edge case: we may have lost date in first row/column
        if first_row:
            for c in range(len(matrix[0])):
                matrix[0][c] = 0

        if first_col:
            for r in range(len(matrix)):
                matrix[r][0] = 0
