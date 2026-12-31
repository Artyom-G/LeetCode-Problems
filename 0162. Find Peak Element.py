# Time Complexity: O(log n)
# Space Complexity: O(1)
# Approach: Binary Search
class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 1: return 0
        if nums[0] > nums[1]: return 0
        if nums[-1] > nums[-2]: return n-1
        l, r = 0, n-1
        while l<=r:
            m = (l+r)//2
            if nums[m-1] < nums[m] and nums[m] > nums[m+1]:
                return m
            elif nums[m] < nums[m+1]:
                l = m + 1
            else:
                r = m - 1
        return -1
