class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        if len(nums) == 0: return 0

        streak = 1
        prevStreak = 0
        res = 1
        start = 0
        for i, num in enumerate(nums):
            if i == 0: continue

            # non-dec
            if nums[i-1] <= num:
                streak += 1
            else:
                res = max(res, streak + 1)
                # Try connecting the previous two streaks
                if prevStreak:
                    if (start < 2 or nums[start-2] <= nums[start]) or \
                       (start == i-1 or nums[start-1] <= nums[start+1]):
                        res = max(res, prevStreak + streak - 1)
                prevStreak = streak
                streak = 1
                start = i

        res = max(res, streak + 1)

        # Check the last two streaks
        if prevStreak:
            if (start < 2 or nums[start-2] <= nums[start]) or \
               (start == len(nums)-1 or nums[start-1] <= nums[start+1]):
                res = max(res, prevStreak + streak - 1)

        return min(len(nums), res)


# Time Complexity: O(n)
# Space Complexity: O(n)
# Approach: Arrays
class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        res = self.longestSubarrayHelper(nums)

        # Theres an edge case where we actually want to trace back and replace a number
        # a weird way to solve it is to just run the same algo backwards and check if its non-increasing
        # its non-incresing if the negative list is non-decreasing
        evilNums = []
        for num in nums[::-1]:
            evilNums.append(-num)
        res = max(res, self.longestSubarrayHelper(evilNums))
        return res
    
    def longestSubarrayHelper(self, nums: List[int]) -> int:
        if len(nums) == 0: return 0
        streak = 1
        streakFaulty = 1
        res = 1
        firstFault = False
        for i, num in enumerate(nums):
            if i == 0: continue
            # non-dec
            if nums[i-1] <= num:
                streak += 1
                streakFaulty += 1
            else:
                if i+1 < len(nums) and nums[i-1] <= nums[i+1]:
                    streakFaulty = streak + 1
                else:
                    streakFaulty = 1
                res = max(res, streak + 1)
                streak = 1
            res = max(res, streakFaulty)
        return res
