# Time Complexity: O(n*n)
# Space Complexity: O(log n) Auxiliary 
# Approach: Quad Tree, Recursion 
"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def rec(t, b, l, r):
            if b == t:
                val = (grid[t][l] == 1)
                return Node(val, True, None, None, None, None)
            else:
                TL = rec(t, (t+b)//2, l, (l+r)//2)
                TR = rec(t, (t+b)//2, (l+r)//2+1, r)
                BL = rec((t+b)//2+1, b, l, (l+r)//2)
                BR = rec((t+b)//2+1, b, (l+r)//2+1, r)
                if TL.val == TR.val and TL.val == TR.val and TL.val == BL.val and TL.val == BR.val and TL.isLeaf and TR.isLeaf and BL.isLeaf and BR.isLeaf:
                    return Node(TL.val, True, None, None, None, None)
                return Node(True, False, TL, TR, BL, BR)
        n = len(grid)
        return rec(0, n-1, 0, n-1)
