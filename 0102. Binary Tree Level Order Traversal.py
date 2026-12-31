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
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if root is None: return []
        res_nodes = [[root]]
        while len(res_nodes[-1]) != 0:
            res_nodes.append([])
            for node in res_nodes[-2]:
                if node.left:
                    res_nodes[-1].append(node.left)
                if node.right:
                    res_nodes[-1].append(node.right)
        res_nodes.pop()

        # Convert nodes to vals
        # Remove this if question asked for nodes returned instead
        res = []
        for level in res_nodes:
            res.append([])
            for node in level:
                res[-1].append(node.val)

        return res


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

