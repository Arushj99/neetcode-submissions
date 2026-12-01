class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        def valid(k):
            total = 0
            for bananas in piles:
                total += math.ceil(bananas/k) 
            return total
        
        l, r = 1, max(piles)
        
        while l <= r:
            mid = (l + r)//2
            if valid(mid) > h:
                l = mid + 1
            else:
                r = mid - 1
        return l

           
        


            