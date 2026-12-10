# Time complexity:O(n)
# Spcace complexity:O(1)
class Solution:
    def maxProfit(self, arr: list[int]) -> int:
        lp = arr[0]
        bp = 0
        for i in range(len(arr)):
            if arr[i] < lp:
                lp = arr[i]
            elif arr[i] - lp > bp:
                bp = arr[i] - lp
        return bp
