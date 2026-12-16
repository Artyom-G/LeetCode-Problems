# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Arrays
class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        res = 1
        isInc = None
        streak = 0
        for i, num in enumerate(nums):
            if i == 0:
                continue
            # inc
            if nums[i-1] < num:
                if isInc != True:
                    streak = 2
                else:
                    streak += 1
                isInc = True
            
            # inc
            elif nums[i-1] > num:
                if isInc != False:
                    streak = 2
                else:
                    streak += 1
                isInc = False

            # equal
            else:
                streak = 1
                isInc = None
            
            res = max(res, streak)
        
        return res

