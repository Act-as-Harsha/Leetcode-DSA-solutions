class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        s = lambda x : sum(int(c) for c in str(x))
        mp, ans = {}, 0
        for j, x in enumerate(nums):
            if j>=d:
                k = s(nums[j-d])
                mp[k] = mp.get(k,0)+1
            ans+=mp.get(s(x), 0)
        return ans
        
