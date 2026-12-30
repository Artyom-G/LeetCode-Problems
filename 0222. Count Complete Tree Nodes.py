# Time Complexity: O(log^2 n)
# Space Complexity: O(log n)
# Approach: Binary Search, Bit Manipulation, Recursion, Binary Tree
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        # Find depth (number of edges from root to deepest leaf)
        depth = 0
        temp = root

        while temp.left is not None:
            temp = temp.left
            depth += 1

        # Last level has positions 0 through 2^depth - 1
        max_leaves = (1 << depth) - 1

        def checkLeaf(m):
            # Each bit determines a direction:
            # 0 = left, 1 = right

            def rec(node, bit):
                if node is None:
                    return False

                if bit < 0:
                    return True

                cur_bit = (m >> bit) & 1

                if cur_bit == 0:
                    return rec(node.left, bit - 1)
                else:
                    return rec(node.right, bit - 1)

            return rec(root, depth - 1)

        left = 0
        right = max_leaves
        last_existed = -1

        while left <= right:
            m = (left + right) // 2

            if checkLeaf(m):
                last_existed = m
                left = m + 1
            else:
                right = m - 1

        # Nodes above last level + nodes on last level
        return ((1 << depth) - 1) + (last_existed + 1)
