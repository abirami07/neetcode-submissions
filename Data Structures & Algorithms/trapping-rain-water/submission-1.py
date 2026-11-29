class Solution:
    def trap(self, height: List[int]) -> int:
        
        left = 0
        right = len(height) - 1 
        left_max = height[left]
        right_max = height[right]
        area = 0

        while left < right:
            if height[left] < height[right]:
                left += 1
                left_max = max(height[left], left_max)
                water_left = left_max - height[left] #what we are at is the max 
                area += water_left
            
            else:
                right -= 1
                right_max = max(height[right], right_max)
                water_right = right_max - height[right]
                area += water_right
            
        return area
        
        """
        thinking! 

        area = right_max 
            
        if height[left] = 0:
            left += 1 
        if height[left] > height[left + 1]:
            #we can do something with the water here
        if height[right] < height[right - 1]:
            right -= 1
        else:

        #wait in general, we need to know height[i], height[i+1], and 
        #height[i + 2], when we going from left to right. 
        """


        


