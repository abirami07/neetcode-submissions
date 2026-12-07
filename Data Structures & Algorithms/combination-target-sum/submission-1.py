class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        result = []
        subset = []

        def backtracking(i,remainder):
            if remainder == 0:
                result.append(subset.copy())
                return
            
            if remainder < 0 or i == len(nums):
                return #gone thru the list of nums
            
            #include that number
            subset.append(nums[i])
            backtracking(i, remainder - nums[i])

            #undo that number
            subset.pop()

            #skip that specific number 
            backtracking(i+1,remainder)
        
        backtracking(0, target)
        return result