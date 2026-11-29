class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #brute force solution would be to try each pair with each other. 
        # --> whenever i think of this as the most optimal approach, 
        # i try to then work on a 2 pointer solution 

        left = 0
        right = len(heights) - 1
        max_area = 0

        while left < right: #the two pointers don't cross each other. 
            area = abs(right - left) * min(heights[left], heights[right])
            if heights[left] < heights[right]:
                left += 1 
            else:
                right -= 1  
            max_area = max(max_area, area)

        return max_area

        



        



