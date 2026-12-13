#Timecomplexity:O(n*k)
#Spacecomplexity:O(n)
class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        n = len(nums)
        if n==0:
            return 0
        prime = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47}
        dp  = [1] * n
        for i in range(n):
            for j in range(max(0, i-50), i):
                if (i-j in prime) and dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
        return max(dp)
                
        
