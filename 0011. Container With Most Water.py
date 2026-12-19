# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Two Pointer
class Solution:
    def maxArea(self, height: list[int]) -> int:
        # Two pointer, always shift the smaller of the two lines
        l, r = 0, len(height)-1
        res = 0
        while l <= r:
            h = min(height[l], height[r])
            w = r-l
            res = max(res, w*h)
            if height[l] <= height[r]:
                l+=1
            else:
                r-=1
        return res
