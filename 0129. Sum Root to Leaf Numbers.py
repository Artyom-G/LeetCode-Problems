# Time Complexity: O(n)
# Space Complexity: O(log n)
# Approach: Binary Tree, DFS, Recursion
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:
        S = 0

        def dfs(root, path):
            nonlocal S
            if root is not None:
                path += str(root.val)
                if root.left is None and root.right is None:
                    S += int(path)
                dfs(root.left, path)
                dfs(root.right, path)
        
        dfs(root, "")
        return S
