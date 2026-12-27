#TimeComplexity:(1)
#SpaceComplexity:O(1)
class Solution:
    def maxLevel(self, x: int, fastRate: int, slowRate: int, t: int) -> int:
        while x < 100:
            c = fastRate if x < 70 else slowRate
            if t < c:
                break
            t -= c 
            x += 1
        return x
        
