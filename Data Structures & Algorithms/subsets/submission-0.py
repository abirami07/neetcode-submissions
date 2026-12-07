class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [] #output
        subset = [] #current subset that we are working on

        def backtrack(i): #i is the index of the number that we are deciding to use 
            if i == len(nums):
                result.append(subset.copy()) #went thru the entire list, and last one is just the entire list
                return
            
            #including nums[i]
            subset.append(nums[i])
            backtrack(i+1)

            #undo
            subset.pop()

            #skip nums[i]
            backtrack(i+1)
        
        backtrack(0)
        return result