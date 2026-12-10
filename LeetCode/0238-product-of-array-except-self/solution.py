# TimeComplexity:O(n)
# SpaceComplexity:O(n)
class Solution:
    def productExceptSelf(self, arr: list[int]) -> list[int]:
        ans = [1] * len(arr)
        preffix = 1
        for i in range(len(arr)):
            ans[i] = preffix
            preffix *= arr[i]
        suffix = 1
        for i in range(len(arr) - 1, -1, -1):
            ans[i] *= suffix
            suffix *= arr[i]
        return ans
