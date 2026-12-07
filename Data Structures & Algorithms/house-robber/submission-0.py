class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2 = 0
        prev1 = 0 

        for i in nums:
            current = max(prev1, prev2 + i)
            prev2 = prev1
            prev1 = current
        
        return prev1

