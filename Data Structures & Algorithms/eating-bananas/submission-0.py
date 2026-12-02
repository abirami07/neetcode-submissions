import math 

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        left = 1 #number of bananas 
        right = max(piles) #largest number of bananas 
        
        while left < right:
            mid = (left + right)//2 #possible speed range

            hours = 0

            for i in piles:
                hours += math.ceil(i/mid)
            
            if hours > h:
                left = mid + 1
            else:
                right = mid 
        
        return left
                