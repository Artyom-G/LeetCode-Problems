# Time Complexity: O(n)
# Space Complexity: O(1)
# Approach: Array
class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        # its possible iff the net gas is not negative through the trip
        net_gas = sum(gas) - sum(cost)
        if net_gas < 0: return -1

        # start at s and keep going until the travel becomes negative at e
        # we need to move s, but theres no point moving somewhere between s and e 
        # move to e + 1
        n = len(gas)
        s = 0
        i = 0
        S = 0
        # we know that net gas from 0 to s-1 + net gas from s to n-1 >= 0
        # we know that whatever negative we accumalte from 0 to s-1 will be covered by s to n-1, 
        # so 1 pass of the array is enough
        while i < n: 
            S += gas[i] - cost[i]
            if S < 0:
                s = i + 1
                S = 0
            i += 1

        return s
