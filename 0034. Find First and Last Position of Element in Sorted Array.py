# Time Complexity: O(log n)
# Space Complexity: O(1)
# Approach: Binary Search
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        l, r = 0, n-1
        res1 = -1
        while l<=r:
            m = (l+r)//2
            if nums[m] < target:
                l = m + 1
            elif nums[m] >= target:
                r = m - 1
                if nums[m] == target: res1 = m

        l, r = 0, n-1
        res2 = -1
        while l<=r:
            m = (l+r)//2
            if nums[m] <= target:
                l = m + 1
                if nums[m] == target: res2 = m
            elif nums[m] > target:
                r = m - 1

        return [res1, res2]
