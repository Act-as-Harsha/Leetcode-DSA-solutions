# Time Complexity: O(n)
# Space Complexity: O(256)
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        hm = [-1] * 256
        max_len = 0
        r = 0
        l = 0
        while r < n:
            if hm[ord(s[r])] != -1:
                if hm[ord(s[r])] >= l:
                    l = hm[ord(s[r])] + 1
            length = r - l + 1
            max_len = max(length, max_len)
            hm[ord(s[r])] = r
            r += 1
        return max_len

