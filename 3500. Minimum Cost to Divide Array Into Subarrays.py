# Time Complexity: O(n^2)
# Space Complexity: O(n)
# Approach: DP, Prefix Sum
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        # Prefix sums of nums and cost for O(1) subarray sum queries
        N = [nums[0]]
        for num in nums[1:]:
            N.append(num + N[-1])
        
        C = [cost[0]]
        for c in cost[1:]:
            C.append(c + C[-1])

        n = len(nums)

        # dp[r] = minimum cost to partition nums[0:r]
        # dp[0] = 0 since an empty prefix has no cost
        dp = [float('inf')] * (n+1)
        dp[0] = 0

        # Consider every possible ending position r (exclusive)
        for r in range(1, n+1):

            # Try every possible starting position l of the last partition
            for l in range(r):

                # Base cost of partition [l, r-1]:
                # prefix sum of nums up to r-1 * sum of cost[l:r]
                partition_cost = N[r-1] * (C[r-1] - (C[l-1] if l > 0 else 0))

                # Each new partition increases the partition index by 1
                # for all elements from l to the end of the original array.
                # Therefore, charge k * sum(cost[l:n]) for this boundary.
                # This eliminates the need to track partition count in DP.
                extra = k * (C[-1] - (C[l-1] if l > 0 else 0))

                # Combine the optimal partitioning of nums[0:l]
                # with the new partition [l, r-1]
                dp[r] = min(
                    dp[r],
                    dp[l] + partition_cost + extra
                )

        return dp[n]


# Time Complexity: O(n^3)
# Space Complexity: O(n^2)
# Approach: DP, Prefix Sum
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        N = [nums[0]]
        for num in nums[1:]:
            N.append(num + N[-1])
        
        C = [cost[0]]
        for c in cost[1:]:
            C.append(c + C[-1])
        
        # Cost of ith partition [l, r]:
        # (N[r] + k*i) * (C[r] - C[l-1])
        # = N[r]*(C[r] - C[l-1]) + k*i*(C[r] - C[l-1])
        #
        # Split the interval at r', where l <= r' < r:
        #
        # = N[r]*(C[r] - C[l-1])
        # + k*i*(C[r] - C[r'])
        # + k*i*(C[r'] - C[l-1])
        #
        # = N[r]*(C[r] - C[l-1])
        # + k*i*(C[r] - C[r'])
        # + k*(i-1)*(C[r'] - C[l-1])
        # + k*(C[r'] - C[l-1])

        # Minimize total cost of all partitions with DP
        n = len(nums)
        F = [[0] * n for i in range(n)]
        G = [[0] * n for i in range(n)]
        for l in range(n):
            for r in range(l, n):
                print(l, r)
                if l-1 >=0: 
                    F[l][r] = N[r]*(C[r] - C[l-1])
                    G[l][r] = k*(C[r]-C[l-1])
                else: 
                    F[l][r] = N[r]*C[r]
                    G[l][r] = k*C[r]
        
        dp = [[float('inf')] * n for _ in range(n+1)]

        for r in range(n):
            dp[1][r] = F[0][r] + G[0][r]

        for i in range(2, n+1):
            for r in range(i-1, n):
                for l in range(i-1, r+1):
                    dp[i][r] = min(
                        dp[i][r],
                        dp[i-1][l-1] + F[l][r] + i*G[l][r]
                    )

        return min(dp[i][n-1] for i in range(1, n+1))
  
