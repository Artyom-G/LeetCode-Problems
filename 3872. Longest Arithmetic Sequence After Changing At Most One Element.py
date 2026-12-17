# Time Complexity: O(n)
# Space Complexity: O(n)
# Approach: Prefix/Suffix, DP, Array
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        if len(nums) <= 2: return len(nums)

        n = len(nums)

        # Longest arithmetic subarray ending at i
        L = [1, 2]
        diff = nums[1] - nums[0]
        for i, num in enumerate(nums):
            if i < 2: continue
            if nums[i] - nums[i-1] == diff:
                L.append(L[-1] + 1)
            else:
                diff = nums[i] - nums[i-1]
                L.append(2)

        # Longest arithmetic subarray starting at i
        R = [1] * n
        R[-2] = 2
        for i in range(n-3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                R[i] = R[i+1] + 1
            else:
                R[i] = 2

        res = min(n, max(L) + 1)

        for i in range(1, n-1):
            # Change nums[i] to connect both sides
            if (nums[i+1] - nums[i-1]) % 2 == 0:
                diff = (nums[i+1] - nums[i-1]) // 2

                left = 1
                right = 1

                if i >= 2 and nums[i-1] - nums[i-2] == diff:
                    left = L[i-1]

                if i+2 < n and nums[i+2] - nums[i+1] == diff:
                    right = R[i+1]

                res = max(res, left + 1 + right)

        return min(n, res)
