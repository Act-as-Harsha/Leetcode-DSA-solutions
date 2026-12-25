# Time Complexity: O(N log N)
# Space Complexity: O(N)
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if sorted(s) == sorted(t):
            return True
        else:
            return False
        
