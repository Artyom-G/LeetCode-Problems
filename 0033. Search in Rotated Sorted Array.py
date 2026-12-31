# Time Complexity: O(log n)
# Space Complexity: O(log n)
# Approach: Binary Search
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        if n == 0:
            return -1
        
        def findSmallest():
            l, r = 0, n - 1
            while l < r:
                m = (l + r) // 2
                if nums[m] > nums[r]:
                    l = m + 1
                else:
                    r = m
            return l

        smallest = findSmallest()

        def cyclicize(k):
            nonlocal smallest
            return (smallest + k) % n

        l, r = 0, n - 1
        while l <= r:
            m = (l+r)//2
            if nums[cyclicize(m)] < target:
                l = m + 1
            elif nums[cyclicize(m)] > target:
                r = m - 1
            else:
                return cyclicize(m)
        return -1
