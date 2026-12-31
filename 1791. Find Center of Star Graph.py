#Time Compexity: O(1)
#Space Complexity: O(1)
#Approach: Is
class Solution:
    def findCenter(self, edges: List[List[int]]) -> int:
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]


# Time Complexity: O(1)
# Space Complexity: O(1)
# Approach: Graphs
class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        v1, v2, v3, v4 = edges[0][0], edges[0][1], edges[1][0], edges[1][1]
        if v1 == v3 or v1 == v4:
            return v1
        if v2 == v3 or v2 == v4:
            return v2
