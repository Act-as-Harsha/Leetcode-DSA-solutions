#Timecomplexity:O(n)
#SpaceComplexity:O(k)
class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        s = {}
        c = 0
        for i, x in enumerate(nums):
            if x in s:
                c += 1
            s[x] = i
        return c
        
