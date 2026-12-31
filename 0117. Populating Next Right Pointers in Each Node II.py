# Time Complexity: O(n)
# Space Complexity: O(n)
# Approach: BFS, Binary Tree
"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, left: 'Node' = None, right: 'Node' = None, next: 'Node' = None):
        self.val = val
        self.left = left
        self.right = right
        self.next = next
"""
class Solution:
    def connect(self, root: 'Node') -> 'Node':
        if root is None: return root
        q = deque([(root, 1)])
        last, last_level = None, 0
        while len(q) > 0:
            node, level = q.popleft()
            if node.left:
                q.append((node.left, level+1))
            if node.right:
                q.append((node.right, level+1))
            if last_level == level:
                last.next = node
            last, last_level = node, level
        return root
