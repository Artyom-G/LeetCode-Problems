# Time Complexity: O(nlogn)
# Space Complexity: O(1)
# Approach: Sort
class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        if len(points) < 2: return len(points)
        # Idea: Count the # of overlaps + # of non-overlapping
        # Idea: find first overlap, burst those balloons, do this until no overlaps
        points.sort(key=lambda x: x[0])
        left, right = None, None
        count = 0
        n = len(points)
        for j in range(n):
            i = n-1-j
            p = points[i]
            start, end = p
            if left is None:
                left = start
                right = end
            elif not (right < start or left > end): # if overlapping
                left = max(left, start)
                right = min(right, end)
            else:
                left, right = start, end
                count += 1
        count += 1
        return count
