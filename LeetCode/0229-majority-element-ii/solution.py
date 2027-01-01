#Timecomplexity:O(n)
#SpaceComplexity:O(n)
class Solution:
    def majorityElement(self, arr: list[int]) -> list[int]:
        n = len(arr)
        hm = {}
        for i in arr:
            hm[i] = hm.get(i, 0) + 1
        r = []
        for i in hm:
            if hm[i] > n//3:
                r.append(i)
        return r
        
