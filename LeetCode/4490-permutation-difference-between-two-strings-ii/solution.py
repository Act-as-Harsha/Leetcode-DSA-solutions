
#TimeComplexity:O(n)
#SpaceComplexity:O(n)
from collections import defaultdict
class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        pos_s = defaultdict(list)
        pos_t = defaultdict(list)
        for i, ch in enumerate(s):
            pos_s[ch].append(i)
        for j, ch in enumerate(t):
            pos_t[ch].append(j)
        t = 0
        for ch, indices_s in pos_s.items():
            indices_t = pos_t[ch]
            for i, j in zip(indices_s, indices_t):
                t += abs(i-j)
        return t
        
        
