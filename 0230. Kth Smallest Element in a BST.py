# Time Complexity: O(k+h)
# Space Complexity: O(h)
# Approach: DFS, Binary Tree, Recursion
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        count = 0

        def dfs(node):
            nonlocal count

            if not node:
                return None

            left = dfs(node.left)
            if left is not None:
                return left

            count += 1
            if count == k:
                return node.val

            return dfs(node.right)

        return dfs(root)



# Time Complexity: O(n)
# Space Complexity: O(h)
# Approach: DFS, Binary Tree, Recursion
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        count = 0
        answer = -1
        def dfs(node=root):
            nonlocal count
            nonlocal answer
            if node is not None:
                dfs(node.left)
                count += 1
                if count == k: return node.val
                dfs(node.right)
        dfs()
        return answer
