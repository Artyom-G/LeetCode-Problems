# Time Complexity: O(n) for preprocessing and O(1) for other ops
# Space Complexity: O(n)
# Approach: DFS, Array, Recursion, Binary Tree
# NOTE: This is cheating since tree must be constant
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class BSTIterator:

    def __init__(self, root: TreeNode | None):
        self.inorder = []
        self.i = -1
        def dfs(node=root):
            if node is not None:
                dfs(node.left)
                self.inorder.append(node.val)
                dfs(node.right)
        dfs()

    def next(self) -> int:
        self.i+=1
        return self.inorder[self.i]

    def hasNext(self) -> bool:
        return self.i <= len(self.inorder)-2


# Your BSTIterator object will be instantiated and called as such:
# obj = BSTIterator(root)
# param_1 = obj.next()
# param_2 = obj.hasNext()
