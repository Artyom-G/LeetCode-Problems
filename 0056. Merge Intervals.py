# Time Complexity: O(n log n) (depends on sort)
# Space Complexity: O(log n) (depends on sort)
# Approach: Sort
class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort(key=lambda x: x[0])
        res = []
        for i in intervals:
            start, end = i[0], i[1]

            if len(res) > 0: 
                last_start, last_end = res[-1][0], res[-1][1]
                if last_end >= start:
                    res.pop()
                    res.append([last_start, max(last_end, end)])
                else:
                    res.append([start, end])
            else:
                res.append([start, end])
        return res
