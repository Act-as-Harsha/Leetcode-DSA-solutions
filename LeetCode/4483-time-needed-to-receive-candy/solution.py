class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        bob_pos = numChildren
        time = 0
        while True:
            child_share = 8
            adult_share = 4
            if numAdults < adult_share:
                child_share += adult_share - numAdults
                adult_share = numAdults
            else:
                if numChildren + 1 < child_share:
                    adult_share += child_share - (numChildren+1)
                    child_share = numChildren + 1
            if bob_pos < child_share:
                return time
            numChildren = max(0, numChildren - child_share)
            bob_pos -= child_share
            numAdults = max(0, numAdults - adult_share)
            time+=5
        
