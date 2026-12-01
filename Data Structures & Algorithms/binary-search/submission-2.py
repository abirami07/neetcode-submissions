class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        left = 0
        right = len(nums) - 1

        """
        if target not in nums:
            return -1
        """ # cant do this line because it takes O(n) time, and we want binary search to     stay within O(log n)

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            elif nums[mid] > target:
                right = mid - 1
            else:
                return mid
        
        return -1
            


        

        
        

