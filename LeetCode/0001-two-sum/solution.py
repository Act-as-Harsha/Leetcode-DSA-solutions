class Solution:
    def twoSum(self, arr: list[int], target: int) -> list[int]:
        r = []
        for i in range(len(arr)):
            if target - arr[i] in r:
                return(arr.index(target-arr[i]), i)
            r.append(arr[i])
        return []
        
        
