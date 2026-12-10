# Time Complexity: O(R*C)
# Space Complexity: O(1)
# Approach: Binary Search
class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # Imagine the matrix is flattened to an array then i = r * C + c
        # r = i / C
        # c = i % C
        R = len(matrix)
        C = len(matrix[0])
        N = R * C
        left, right = 0, N-1
        while left <= right:
            m = (left+right)//2
            r = m // C
            c = m % C
            if matrix[r][c] < target:
                left = m + 1
            elif matrix[r][c] > target:
                right = m - 1
            else:
                return True
        return False
