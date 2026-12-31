# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Prefix Sum
class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0

        prev, res = nums[0], nums[0]
        for num in nums[1:]:
            prev = max(prev + num, num)
            res = max(res, prev)

        # Now a cyclic solution that includes nums[0]
        prefix = sum(nums)
        suffix = 0
        max_suffix = 0

        for i in range(n - 1, 0, -1):
            prefix -= nums[i]

            # Best suffix strictly after i
            res = max(res, prefix + max_suffix)

            suffix += nums[i]
            max_suffix = max(max_suffix, suffix)

        return res
