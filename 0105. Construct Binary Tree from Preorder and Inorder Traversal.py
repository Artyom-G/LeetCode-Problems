# Time Complexity: O(n)
# Space Complexity: O(n)
# Approach: Hash-map, Binary Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if len(preorder) == 0: return None
        in_indices = {}
        for i, num in enumerate(inorder):
            in_indices[num] = i
        pre_to_in = {}
        for i, num in enumerate(preorder):
            pre_to_in[i] = in_indices[num]

        def buildTreeHelper(root_i, in_left, in_right):
            if in_left > in_right:
                return None

            root_in_i = pre_to_in[root_i]

            root = TreeNode(preorder[root_i], None, None)
            root.left = buildTreeHelper(root_i+1, in_left, root_in_i-1)
            root.right = buildTreeHelper(root_i+(root_in_i-in_left)+1, root_in_i+1, in_right)
            return root

        return buildTreeHelper(0, 0, len(inorder)-1)
        
