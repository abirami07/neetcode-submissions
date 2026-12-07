class Solution:
    def canJump(self, nums: List[int]) -> bool:
        
        furthest = 0
        for i in range(len(nums)):
           #use the greedy method

            if i > furthest:
                return False
            
            #max at each index i 
            furthest = max(furthest, i + nums[i])

        return True

