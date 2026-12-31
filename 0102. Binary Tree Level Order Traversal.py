# Time Complexity: O(n)
# Space Complexity: O(n)
# Approach: BFS, Binary Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None: return []
        q = deque([(root, 0)])
        res = []
        last_level = -1
        while len(q) != 0:
            node, level = q.popleft()
            if node.left:
                q.append((node.left, level+1))
            if node.right:
                q.append((node.right, level+1))
            if level != last_level:
                res.append([])
            res[-1].append(node.val)
            last_level = level
        return res
