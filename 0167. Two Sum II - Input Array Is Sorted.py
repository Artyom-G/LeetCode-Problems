# Time Complexity: O(n logn)
# Space Complexity: O(1)
# Approach: Binary Search
class Solution:
    def binarySearch(self, target):
        l, r = 0, len(self.nums)-1
        while l <= r:
            m = (l+r)//2
            if self.nums[m] == target:
                return m
            elif self.nums[m] < target:
                l = m+1
            elif self.nums[m] > target:
                r = m-1
        return -1

    def twoSum(self, nums: list[int], target: int) -> list[int]:
        self.nums = nums
        for i, num in enumerate(nums):
            j = self.binarySearch(target-num)
            if j >= 0: 
                if i==j:
                    if j+1 < len(nums) and num == nums[j+1]:
                        return [i+1, j+2] # 1-indexed
                    elif j-1 >= 0 and num == nums[j-1]:
                        return [i+1, j] # 1-indexed
                else:
                    return [i+1, j+1] # 1-indexed
