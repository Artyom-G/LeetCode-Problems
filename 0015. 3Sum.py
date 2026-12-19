# Time Complexity: O(n^2)
# Space Complexity: O(n)
# Approach: Two Pointer
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        res = []
        n = len(nums)

        for i in range(n-2):
            if i-1 >= 0 and nums[i-1] == nums[i]:
                continue
            num = nums[i]
            l, r = i+1, n-1

            while l < r:
                if r+1 < n and nums[r+1] == nums[r]:
                    r-=1
                    continue
                if l-1 >= i+1 and nums[l-1] == nums[l]:
                    l+=1
                    continue
                s = nums[l] + nums[r] + num
                if s < 0:
                    l+=1
                elif s > 0:
                    r-=1
                else:
                    res.append([num, nums[l], nums[r]])
                    l+=1
        return res


# Time Complexity: O(n^2)
# Space Complexity: O(n) but could even be O(1) if different sort is used
# Approach: 2 Pointer, Two-Sum
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            
            j = i + 1
            k = len(nums) - 1

            while j < k:
                total = nums[i] + nums[j] + nums[k]

                if total > 0:
                    k -= 1
                elif total < 0:
                    j += 1
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1

                    while nums[j] == nums[j-1] and j < k:
                        j += 1
        
        return res


# Time Complexity: O(n^2 logn)
# Space Complexity: O(n)
# Approach: Binary Search
# Note: did not TLE
class Solution:
    def binarySearch(self, target, l, r):
        while l <= r:
            m = (l+r)//2
            if self.nums[m] < target:
                l = m+1
            elif self.nums[m] > target:
                r = m-1
            else:
                return m
        return -1
    
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        self.nums = sorted(nums)
        res = []
        n = len(self.nums)
        for i in range(n-2):
            if self.nums[i] > 0: # No point searching this
                break
            if i-1 >= 0 and self.nums[i-1] == self.nums[i]: 
                continue
            for j in range(i+1, n-1):
                if j-1 >= i+1 and self.nums[j-1] == self.nums[j]: 
                    continue
                if self.nums[i] + self.nums[j] > 0: # No point searching this
                    break
                
                target = -self.nums[i] - self.nums[j]
                if target < self.nums[j+1]:
                    break
                if target > self.nums[-1]:
                    continue
                k = self.binarySearch(target, j+1, len(self.nums)-1)
                if k != -1:
                    res.append([self.nums[i], self.nums[j], self.nums[k]])
        return res


# Time Complexity: O(n^2)
# Space Complexity: O(n)
# Approach: Two Sum
# Note: TLE
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        def twoSum(self, nums: List[int], target: int) -> List[int]:
            dic = defaultdict(lambda: None) 
            output = []
            for i in range(len(nums)):
                second = target - nums[i]
                if dic[second] != None:
                    output.append([i, dic[second]])
                dic[nums[i]] = i
            return output
        
        nums.sort()
        output = []
        output_dic = {}
        seen = set()
        for x in range(len(nums)):
            if(nums[x] not in seen):
                solutions = twoSum(self, nums, -nums[x])
                for solution in solutions:
                    y, z = solution
                    #print(y, z)
                    if(y != x != z):
                        sol = sorted([nums[x], nums[y], nums[z]])
                        #print(sol)
                        if tuple(sol) not in output_dic:
                            output_dic[tuple(sol)] = 1
                            output.append(sol)
                seen.add(nums[x])
        
        return output
