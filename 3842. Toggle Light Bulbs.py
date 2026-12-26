# Time Complexity: O(nlogn)
# Space Complexity: O(n)
# Approach: Hashmap, Sort
class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        isOn = {}
        for bulb in bulbs:
            if bulb in isOn:
                isOn[bulb] = not isOn[bulb]
            else:
                isOn[bulb] = True
        
        res = []
        for bulb in isOn:
            if isOn[bulb]:
                res.append(bulb)
        return sorted(res)
