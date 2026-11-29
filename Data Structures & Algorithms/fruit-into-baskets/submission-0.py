class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        basket = {}
        result = 0
        left = 0
        
        for right in range(len(fruits)):
            fruit = fruits[right] #add the first fruit in 
            basket[fruit] = basket.get(fruit, 0) + 1

            #shrinking the window if we have more than 2 types
            while len(basket) > 2:
                basket[fruits[left]] -= 1 #removes one occurance of the type

                #fruits[left] = key. basket[key] = value
                if basket[fruits[left]] == 0:
                    basket.pop(fruits[left]) #or can say del basket[fruits[left]]
            
                left += 1

            #update the longest valid window
            result = max(result, right - left + 1)
            
        return result
