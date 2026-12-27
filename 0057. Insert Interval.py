# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Insertion Sort
class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        # Assume the new overlaps, find the start and end indices of overlapping
        start_i, end_i = -1, -1
        for i, I in enumerate(intervals):
            if start_i == -1 and newInterval[0] <= I[1]:
                start_i = i
            if newInterval[1] >= I[0]:
                end_i = i
            
        # Edge Case: the interval does not overlap anything, should change to insertion sort for O(n) and in-place
        if end_i < start_i or start_i == -1 or end_i == -1:
            res = sorted((intervals + [newInterval]), key=lambda x: x[0])
            return res

        # Merge the overlapping intervals
        res = []
        for i, I in enumerate(intervals):
            if start_i == i:
                res.append([min(intervals[start_i][0], newInterval[0]), max(intervals[end_i][1], newInterval[1])])
            elif start_i <= i and i <= end_i:
                continue
            else:
                res.append([I[0], I[1]])
        return res
        
