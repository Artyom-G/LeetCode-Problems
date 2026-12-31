# Time Complexity: O(n)
# Space Complexity: O(n) (but O(1) auxiliry if the question wanted nodes as the result)
# Approach: BFS, Binary Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None: return []
        res_nodes = [[root]]
        order = 1
        while len(res_nodes[-1]) != 0:
            level = []
            for node in res_nodes[-1][::order]:
                if node.left:
                    level.append(node.left)
                if node.right:
                    level.append(node.right)
            res_nodes.append(copy.copy(level[::order*(-1)]))
            order*=-1
        res_nodes.pop()

        # Convert nodes to vals
        # Remove this if question asked for nodes returned instead
        res = []
        for i, level in enumerate(res_nodes):
            res.append([])
            for node in level:
                res[-1].append(node.val)

        return res
