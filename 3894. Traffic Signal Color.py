# Time Complexity: O(1)
# Space Complexity: O(1)
# Approach: None
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0: return "Green"
        elif timer == 30: return "Orange"
        elif 30 < timer <= 90: return "Red"
        else: return "Invalid" 
    
