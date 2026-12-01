"""
brute force:
loop through piles
sum up the values
divide sum by h
find integer rate required to finish. (upper bound) -to the next larger number
find that integer or greater in piles (loop through piles again)
O (n)

"""

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        #h >= len(piles)
        #k = max in 1 to maxVal(piles)
        #
        l,r = 1, max(piles)

        res = r

        while l<=r:
            k = (l+r) //2
            hours = 0
            for p in piles:
                hours+= math.ceil(p/k) #rounded up
            
            if hours <= h:
                res = min(res, k)
                r = k -1
            else:
                l = k +1
        return res
